"""전이 실험 1 채점 (data/transfer_nycc/plan.md 대로). 사용: python tools/nycc_score.py"""
import json, os, sys, collections
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "C:/project2602/data/transfer_nycc/"
B = os.environ["LOCALAPPDATA"] + "/Temp/nycc/"
key = {k["id"]: k for k in json.load(open(ROOT + "answer_key.json", encoding="utf-8"))}
C = ["N0", "NC", "N1"]
ans = {c: {} for c in C}
for c in C:
    for b in range(1, 5):
        p = f"{B}{c}_b{b}/out/answers.json"
        if os.path.exists(p):
            for a in json.load(open(p, encoding="utf-8")):
                ans[c][a["id"]] = a
ids = sorted(set(key) & set.intersection(*(set(ans[c]) for c in C)))
print(f"문제 {len(key)}개 중 세 조건 모두 답한 것 {len(ids)}개")
corr = {c: np.array([str(ans[c][i].get("pick", "")).strip().upper()[:1] == key[i]["answer"] for i in ids], int) for c in C}
contest = np.array([key[i]["contest"] for i in ids])
src = np.array([key[i]["source"] for i in ids])


def boot(d, n=2000, seed=2602):
    rng = np.random.default_rng(seed)
    g = np.unique(contest); idx = {k: np.where(contest == k)[0] for k in g}
    out = [d[np.concatenate([idx[k] for k in rng.choice(g, len(g))])].mean() for _ in range(n)]
    return np.percentile(out, [2.5, 97.5])


res = {"n": len(ids)}
for c in C:
    lo, hi = boot(corr[c].astype(float))
    pa = np.mean([str(ans[c][i].get("pick", "")).strip().upper()[:1] == "A" for i in ids])
    res[c] = dict(acc=round(corr[c].mean(), 3), ci=[round(lo, 3), round(hi, 3)], pickA=round(pa, 3),
                  crowd=round(corr[c][src == "crowd_winner"].mean(), 3), official=round(corr[c][src == "official_winner"].mean(), 3))
    print(f"{c}: 정답률 {corr[c].mean():.3f} (95% {lo:.3f}~{hi:.3f}) | 군중1위 {res[c]['crowd']:.3f} 편집자 {res[c]['official']:.3f} | A 선택 {pa:.2f}")
for a, b in [("N1", "NC"), ("N1", "N0"), ("NC", "N0")]:
    d = (corr[a] - corr[b]).astype(float); lo, hi = boot(d)
    res[f"{a}-{b}"] = dict(diff=round(d.mean(), 3), ci=[round(lo, 3), round(hi, 3)])
    print(f"{a} − {b}: {d.mean():+.3f} (95% {lo:+.3f}~{hi:+.3f})" + ("  ← 주 비교" if a == "N1" and b == "NC" else ""))
# N1 분해: 정답(상위) 캡션이 쓴 원리 분포
pr = collections.Counter()
for i in ids:
    good = ans["N1"][i].get(key[i]["answer"], {})
    for x in str(good.get("principle", "")).replace(" ", "").split(","):
        pr[x or "빈칸"] += 1
res["N1_winner_principles"] = dict(pr.most_common())
print("상위 캡션의 원리 (N1 분해):", dict(pr.most_common()))
json.dump(res, open(ROOT + "result.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
