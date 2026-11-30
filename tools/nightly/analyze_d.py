"""밤 루프 분석 (날짜 인자). 사용: python analyze_d.py 20261130 [이전 보고 마지막 시각 YYYY-MM-DD-HH-MM-SS]"""
import json, math, collections, re, sys, os, random
sys.stdout.reconfigure(encoding="utf-8")
DATE = sys.argv[1]
SINCE = tuple(int(x) for x in sys.argv[2].split("-")) if len(sys.argv) > 2 else (2026, 11, 29, 18, 56, 19)
snap = json.load(open(f"C:/project2602/data/snapshots/responses_{DATE}.json", encoding="utf-8"))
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
def ts(s):
    m = re.match(r"(\d+)\. (\d+)\. (\d+) (오전|오후) (\d+):(\d+):(\d+)", s)
    y, mo, d, ap, h, mi, se = m.groups(); h = int(h) % 12 + (12 if ap == "오후" else 0)
    return (int(y), int(mo), int(d), h, int(mi), int(se))

RESEARCHER = {"8nikonde", "pihk2ait"}
nick_by_base = collections.defaultdict(set)
for r in R: nick_by_base[base(r["세션"])].add(r["심사자"])
def is_researcher(r):
    nick = r["심사자"]
    b = base(r["세션"])
    return b in RESEARCHER or nick == "test" or nick.endswith("/test") or any(n == "test" or n.endswith("/test") for n in nick_by_base[b])

sess_rows = collections.defaultdict(list)
for r in R: sess_rows[r["세션"]].append(r)
bad_new, bad_old = set(), set()
for s, rs in sess_rows.items():
    for r in rs:
        i = r["제목 ID"]
        if i in ("A905", "A906", "A907", "A908"):
            t = r["제목"]
            want = "괜찮음" if "괜찮음" in t else ("별로" if "별로" in t else None)
            if want and r["평가"] != want: bad_new.add(s)
        if i in ("A901", "A902", "A903", "A904") and r["평가"] == "웃김": bad_old.add(s)
fast = set()
for s, rs in sess_rows.items():
    t_ = [float(r["초"]) for r in rs if re.match(r"^[0-9.]+$", r["초"] or "")]
    if t_ and sum(t < 0.8 for t in t_) > len(t_) / 2: fast.add(s)

print("rows", len(R), "sessions", len(sess_rows), "last ts", R[-1]["시각"])
res_sess = sorted({r["세션"] for r in R if is_researcher(r)})
print("researcher sessions", res_sess, "rows", sum(is_researcher(r) for r in R))
print("bad_new", bad_new, "bad_old", bad_old, "fast", fast)

keep = [r for r in R if not is_researcher(r) and r["세션"] not in bad_new and r["세션"] not in fast
        and not r["제목 ID"].startswith("A9")]
last = {}
for r in keep: last[(r["세션"], r["제목 ID"])] = r
D = list(last.values())
print("clean ratings", len(D), "sessions", len({r['세션'] for r in D}), "base sessions", len({base(r['세션']) for r in D}))
persons = collections.Counter(age_sex(r) + (r["심사자"],) for r in D)
print("persons (age,sex,nick)", len(persons)); [print("  ", k, v) for k, v in sorted(persons.items())]
print("funny overall", sum(r['평가'] == '웃김' for r in D), len(D))
D_old = [r for r in D if base(r["세션"]) not in {base(s) for s in bad_old}]
print("old-rule sensitivity: excl ratings", len(D) - len(D_old), "funny %.3f vs %.3f" % (
    sum(r['평가'] == '웃김' for r in D) / len(D), sum(r['평가'] == '웃김' for r in D_old) / len(D_old)))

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
def line(c, rs):
    n, k, p, lo, hi = stat(rs)
    return f"  {c:14s} n={n:4d} 웃김={k:3d} {p*100:5.1f}% [{lo*100:5.1f},{hi*100:5.1f}]" if n else f"  {c:14s} n=0"

def pref(i): return re.match(r"[A-Z]+", i).group(0)
def num(i): return int(re.sub(r"\D", "", i) or 0)
def cond(i):
    p, n = pref(i), num(i)
    if p in ("B", "G", "K") and 700 <= n < 800: return "v6" + p
    if p == "B" and n >= 800: return "v7B"
    if p == "N": return "v7N"
    if p == "H": return "v7H"
    if p == "A" and 801 <= n <= 899: return "A8xx(사람)"
    return p
for r in D: r["_c"] = cond(r["제목 ID"])
byc = collections.defaultdict(list)
for r in D: byc[r["_c"]].append(r)
print("\n조건별 (전체 회차)")
for c in sorted(byc): print(line(c, byc[c]))
r1 = [r for r in D if r["회차"] in ("1", "")]
byc1 = collections.defaultdict(list)
for r in r1: byc1[r["_c"]].append(r)
print("\n조건별 (1판만)")
for c in sorted(byc1): print(line(c, byc1[c]))
for lab, B_ in (("전체", byc), ("1판", byc1)):
    for a, b in (("v6K", "v6G"), ("v6G", "v6B"), ("v6K", "v6B")):
        n1, k1, *_ = stat(B_[a]); n2, k2, *_ = stat(B_[b])
        if n1 and n2: print(lab, a, "-", b, "diff %.3f [%.3f, %.3f]" % newcombe(k1, n1, k2, n2))
# 확증 주 분석 (사진 짝 K-G, 1판) - 참고용 부트스트랩
pg = collections.defaultdict(lambda: {"G": [], "K": []})
for r in byc1["v6G"]: pg[r["짤"]]["G"].append(r["평가"] == "웃김")
for r in byc1["v6K"]: pg[r["짤"]]["K"].append(r["평가"] == "웃김")
pairs = [(sum(v["K"]) / len(v["K"]) - sum(v["G"]) / len(v["G"])) for v in pg.values() if v["G"] and v["K"]]
if pairs:
    rng = random.Random(1); bs = []
    for _ in range(10000):
        s = [rng.choice(pairs) for _ in pairs]; bs.append(sum(s) / len(s))
    bs.sort(); print("1판 사진 짝 K-G: 사진 %d장, 평균 %.3f, 부트스트랩 [%.3f, %.3f]" % (len(pairs), sum(pairs) / len(pairs), bs[250], bs[9749]))

# 측정기
ctrl = json.load(open(r"C:/project2602/data/controls_v10.json", encoding="utf-8"))
cl = ctrl if isinstance(ctrl, list) else ctrl.get("items", ctrl)
imgs = {c["img"] for c in cl}
hum = [r for r in D if r["_c"] in ("A8xx(사람)", "v7H") and r["짤"] in imgs]
z = [r for r in D if r["_c"] == "Z"]
nh, kh, *_ = stat(hum); nz, kz, *_ = stat(z)
print("\n측정기:", line("사람(같은 사진)", hum), "\n", line("Z", z))
if nh and nz: print("  diff %.3f [%.3f, %.3f]" % newcombe(kh, nh, kz, nz))
zfirst = min((ts(r["시각"]) for r in R if pref(r["제목 ID"]) == "Z"), default=None)
print("  first Z row", zfirst)
hum_post = [r for r in hum if zfirst and ts(r["시각"]) >= zfirst]
print(line("사람(Z 배포 뒤)", hum_post))
for r in z: print("   Z", r["제목 ID"], r["평가"], r["이유"], r["제목"])

# post-v7
first = {}
for r in R: first.setdefault(base(r["세션"]), ts(r["시각"]))
post = {s for s, t in first.items() if t >= (2026, 11, 29, 19, 8, 57)}
Dp = [r for r in D if base(r["세션"]) in post]
print("\npost-v7 base sessions (clean)", sorted({base(r['세션']) for r in Dp}), "ratings", len(Dp))
bp = collections.defaultdict(list)
for r in Dp: bp[r["_c"]].append(r)
print("v7 이후 새 세션 조건별")
for c in sorted(bp): print(line(c, bp[c]))
for a, b in (("v7N", "v7B"), ("v7H", "v7B"), ("v7H", "v7N"), ("X", "v7N"), ("X", "v7B"), ("Q", "P"), ("R", "P"), ("R", "Q")):
    n1, k1, *_ = stat(bp[a]); n2, k2, *_ = stat(bp[b])
    if n1 and n2: print("  ", a, "-", b, "diff %.3f [%.3f, %.3f]" % newcombe(k1, n1, k2, n2))
# X 승격: 같은 사진 (X 20장)의 N/B
xp = json.load(open(r"C:/project2602/data/loop/20261129/photos.json", encoding="utf-8"))
xp = set(xp if isinstance(xp, list) else xp.get("photos", []))
xfirst = min((ts(r["시각"]) for r in R if pref(r["제목 ID"]) == "X"), default=None)
print("X first row", xfirst)
xs = [r for r in D if r["_c"] == "X"]
same = [r for r in D if r["_c"] in ("v7N", "v7B") and r["짤"] in xp and xfirst and ts(r["시각"]) >= xfirst]
print(line("X", xs)); print(line("N+B 같은 사진(X 배포 뒤)", same))

# 새 웃김
print("\n새 웃김 (SINCE 이후)")
for r in D:
    if r["평가"] == "웃김" and ts(r["시각"]) > SINCE: print("  ", r["제목 ID"], r["_c"], r["짤"], r["제목"], "|", r["심사자"])
print("\n전체 웃김 목록")
for r in D:
    if r["평가"] == "웃김": print("  ", r["제목 ID"], r["_c"], r["제목"])
print("\n별로 이유 (전체)", collections.Counter(r["이유"] for r in D if r["평가"] == "별로"))
print("별로 이유 (SINCE 이후)", collections.Counter(r["이유"] for r in D if r["평가"] == "별로" and ts(r["시각"]) > SINCE))
print("평가 분포", collections.Counter(r["평가"] for r in D))
print("\n이유 by 조건 (v6 G/K, 이해 안 됨)")
for c in ("v6G", "v6K", "v6B", "Q", "P", "R", "X", "v7N", "v7B"):
    rs = [r for r in byc[c] if r["평가"] == "별로"]
    print("  ", c, len(rs), collections.Counter(r["이유"] for r in rs).most_common(4))
print("\n한마디/제안")
for r in R:
    if (r["한마디"] or r["제목 제안"]) and not is_researcher(r):
        print("  ", r["세션"], r["제목 ID"], r["짤"], r["제목"], "|", r["평가"], "|", r["한마디"], "|", r["제목 제안"])
print("본 적 있음", collections.Counter((r["_c"], r["본 적 있음"]) for r in D if r["본 적 있음"] not in ("", "0")))
# 탐색 사진 커버리지
ev = collections.Counter(r["짤"] for r in D)
v7imgs = sorted({i["img"] for i in live["items"] if pref(i["id"]) == "N"})
print("\nv7/v7b photos", len(v7imgs), "rated photos", sum(1 for i in v7imgs if ev[i]))
cand = [i for i in v7imgs if i not in xp]
cnt = collections.Counter(ev[i] for i in cand)
print("non-X v7 photos by rating count", sorted(cnt.items()))
os.makedirs(f"C:/project2602/data/loop/{DATE}", exist_ok=True)
mn = sorted(cand, key=lambda i: ev[i])
# 평가 적은 순, 동률은 시드 무작위
rng = random.Random(int(DATE))
grp = collections.defaultdict(list)
for i in cand: grp[ev[i]].append(i)
pick = []
for k in sorted(grp):
    g = sorted(grp[k]); rng.shuffle(g)
    pick += g[: 20 - len(pick)]
    if len(pick) >= 20: break
print("pick", sorted(pick), "counts", [ev[i] for i in pick])
print("missing", [p for p in pick if not os.path.exists(f"C:/project2602/web/img/{p}.jpg")])
json.dump(sorted(pick), open(f"C:/project2602/data/loop/{DATE}/_pick.json", "w"))
