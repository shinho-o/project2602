import json, math, collections, re, sys
sys.stdout.reconfigure(encoding="utf-8")
snap = json.load(open(r"C:/project2602/data/snapshots/responses_20261129.json", encoding="utf-8"))
rows = snap["v3 응답"]["values"]
hdr = rows[0]
R = [dict(zip(hdr, r + [""] * (len(hdr) - len(r)))) for r in rows[1:]]
live = json.load(open(r"C:/project2602/data/live_set_v7.json", encoding="utf-8"))
caps = {i["id"]: i for i in live["items"]}

def base(s): return s.split("-")[0]
def age_sex(r):
    a, s = r["나이"], r["성별"]
    if not a and "/" in r["심사자"]:
        p = r["심사자"].split("/")
        if len(p) >= 2: a, s = p[0], p[1]
    return a, s

RESEARCHER = {"8nikonde", "pihk2ait"}
def is_researcher(r):
    nick = r["심사자"]
    return base(r["세션"]) in RESEARCHER or nick == "test" or nick.endswith("/test")

# attention: A905~A908 instructed; A901~A904 old
sess_rows = collections.defaultdict(list)
for r in R: sess_rows[r["세션"]].append(r)
bad_new, bad_old = set(), set()
for s, rs in sess_rows.items():
    for r in rs:
        i = r["제목 ID"]
        if i in ("A905", "A906", "A907", "A908"):
            # instructed: '괜찮음' or '별로' per item text
            t = r["제목"]
            want = "괜찮음" if "괜찮음" in t else ("별로" if "별로" in t else None)
            if want and r["평가"] != want: bad_new.add(s)
        if i in ("A901", "A902", "A903", "A904") and r["평가"] == "웃김": bad_old.add(s)
fast = set()
for s, rs in sess_rows.items():
    ts = [float(r["초"]) for r in rs if re.match(r"^[0-9.]+$", r["초"] or "")]
    if ts and sum(t < 0.8 for t in ts) > len(ts) / 2: fast.add(s)

print("rows", len(R), "sessions", len(sess_rows))
print("researcher sessions", sorted({r["세션"] for r in R if is_researcher(r)}))
print("bad_new", bad_new, "bad_old", bad_old, "fast", fast)

keep = [r for r in R if not is_researcher(r) and r["세션"] not in bad_new and r["세션"] not in fast
        and r["제목 ID"][:2] not in ("A9",)]
last = {}
for r in keep: last[(r["세션"], r["제목 ID"])] = r
D = list(last.values())
people = {(base(r["세션"]),) + age_sex(r) for r in D}
print("clean ratings", len(D), "sessions", len({r['세션'] for r in D}), "base sessions", len({base(r['세션']) for r in D}))
persons = collections.Counter(age_sex(r) + (r["심사자"],) for r in D)
print("persons (age,sex,nick)", len(persons)); [print("  ", k, v) for k, v in persons.items()]
times = sorted(r["시각"] for r in R)
print("last ts", R[-1]["시각"])

def wilson(k, n, z=1.96):
    if n == 0: return (float("nan"),) * 2
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)
def newcombe(k1, n1, k2, n2):
    l1, u1 = wilson(k1, n1); l2, u2 = wilson(k2, n2); p1, p2 = k1 / n1, k2 / n2
    d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
def stat(rs):
    n = len(rs); k = sum(r["평가"] == "웃김" for r in rs)
    lo, hi = wilson(k, n) if n else (float("nan"), float("nan"))
    return n, k, (k / n if n else float("nan")), lo, hi

def pref(i): return re.match(r"[A-Z]+", i).group(0)
def num(i): return int(re.sub(r"\D", "", i) or 0)
def cond(i):
    p, n = pref(i), num(i)
    if p == "B" and 700 <= n < 800: return "v6B"
    if p == "G" and 700 <= n < 800: return "v6G"
    if p == "K" and 700 <= n < 800: return "v6K"
    if p == "Z": return "Z"
    if p == "H": return "v7H"
    if p == "N": return "v7N"
    if p == "B" and n >= 800: return "v7B"
    if p == "A" and 801 <= n <= 899: return "A8xx(사람)"
    return p
byc = collections.defaultdict(list)
for r in D: byc[cond(r["제목 ID"])].append(r)
print("\n조건별 (전체 회차)")
for c in sorted(byc):
    n, k, p, lo, hi = stat(byc[c]); print(f"  {c:12s} n={n:4d} 웃김={k:3d} {p:.3f} [{lo:.3f},{hi:.3f}]")
r1 = [r for r in D if r["회차"] in ("1", "")]
byc1 = collections.defaultdict(list)
for r in r1: byc1[cond(r["제목 ID"])].append(r)
print("\n조건별 (1판만, 회차 비어 있으면 1로 봄)")
for c in sorted(byc1):
    n, k, p, lo, hi = stat(byc1[c]); print(f"  {c:12s} n={n:4d} 웃김={k:3d} {p:.3f} [{lo:.3f},{hi:.3f}]")
# G vs K
for a, b in (("v6G", "v6K"), ("v6B", "v6G"), ("v6B", "v6K")):
    n1, k1, *_ = stat(byc[a]); n2, k2, *_ = stat(byc[b])
    if n1 and n2: print(a, b, "diff %.3f [%.3f, %.3f]" % newcombe(k1, n1, k2, n2))
# measurement check: Z vs human on same photos
ctrl = json.load(open(r"C:/project2602/data/controls_v10.json", encoding="utf-8"))
imgs = {c["img"] for c in ctrl}
hum = [r for r in D if cond(r["제목 ID"]) in ("A8xx(사람)", "v7H") and r["짤"] in imgs]
z = [r for r in D if cond(r["제목 ID"]) == "Z"]
print("\n측정기: human n=%d k=%d, Z n=%d k=%d" % (len(hum), sum(r['평가']=='웃김' for r in hum), len(z), sum(r['평가']=='웃김' for r in z)))
# post-v7 sessions (first row after 19:08)
def ts(s):
    m = re.match(r"(\d+)\. (\d+)\. (\d+) (오전|오후) (\d+):(\d+):(\d+)", s)
    y, mo, d, ap, h, mi, se = m.groups(); h = int(h) % 12 + (12 if ap == "오후" else 0)
    return (int(y), int(mo), int(d), h, int(mi), int(se))
first = {}
for r in R: first.setdefault(base(r["세션"]), ts(r["시각"]))
post = {s for s, t in first.items() if t >= (2026, 11, 29, 19, 8, 57)}
print("post-v7 base sessions", post)
# funny captions and reasons, suggestions
print("\n웃김 받은 제목")
for r in D:
    if r["평가"] == "웃김": print("  ", r["제목 ID"], r["짤"], r["제목"])
print("\n별로 이유")
print(collections.Counter(r["이유"] for r in D if r["평가"] == "별로"))
print("\n한마디/제안")
for r in R:
    if r["한마디"] or r["제목 제안"]: print("  ", r["세션"], r["제목 ID"], r["짤"], "|", r["한마디"], "|", r["제목 제안"])
# photo coverage for v7/v7b
ev = collections.Counter(r["짤"] for r in D)
v7imgs = sorted({i["img"] for i in live["items"] if pref(i["id"]) == "N"})
print("\nv7/v7b photos", len(v7imgs), "rated photos", sum(1 for i in v7imgs if ev[i]))
json.dump({"v7imgs_by_count": sorted(v7imgs, key=lambda i: (ev[i], i))}, open(r"C:/project2602/data/loop/20261129/_cov.json", "w"), ensure_ascii=False)
