import json, re, random, os, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
exec(open(r"C:/project2602/tools/nightly/analyze.py", encoding="utf-8").read().split("# photo coverage")[0].replace("print(", "(lambda *a, **k: None)("))
# dialogue heuristic
def is_dia(c):
    c = c.strip()
    return bool(re.search(r"(요|야|해|네|어|지|자|라|까|냐|걸|게|데|다고|!|\?|~|\.\.)[\s.!?~;]*$", c)) and not re.search(r"(는|은|한|된|던|할) ?[가-힣]*$", c[-3:] if False else "")
fun = [r for r in D if r["평가"] == "웃김"]
notf = [r for r in D if r["평가"] != "웃김"]
print("dialogue share funny %d/%d, others %d/%d" % (sum(is_dia(r["제목"]) for r in fun), len(fun), sum(is_dia(r["제목"]) for r in notf), len(notf)))
L = [len(r["제목"]) for r in fun]; L2 = [len(r["제목"]) for r in notf]
print("len funny %.1f others %.1f" % (sum(L) / len(L), sum(L2) / len(L2)))
# sensitivity old attention rule
D2 = [r for r in D if base(r["세션"]) != "f6m298n9"]
print("old-rule excluded ratings", len(D) - len(D2), "funny rate all %.3f vs excl %.3f" % (sum(r['평가']=='웃김' for r in D)/len(D), sum(r['평가']=='웃김' for r in D2)/len(D2)))
print("overall funny", sum(r['평가']=='웃김' for r in D), len(D))
# per age 20-29
D3 = [r for r in D if age_sex(r)[0].isdigit() and 20 <= int(age_sex(r)[0]) <= 29]
print("20s ratings", len(D3), sum(r['평가']=='웃김' for r in D3))
# pick 20 photos
v7imgs = sorted({i["img"] for i in live["items"] if pref(i["id"]) == "N"})
ev = collections.Counter(r["짤"] for r in D)
zero = [i for i in v7imgs if ev[i] == 0]
pick = sorted(random.Random(20261129).sample(zero, 20))
print("pick", pick)
print("missing", [p for p in pick if not os.path.exists(f"C:/project2602/web/img/{p}.jpg")])
json.dump(pick, open(r"C:/project2602/data/loop/20261129/_pick.json", "w"))
