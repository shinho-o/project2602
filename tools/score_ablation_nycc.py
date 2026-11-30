"""층 빼 보기 채점 (data/transfer_nycc/ablation_plan.md 대로). train_taste_nycc_v2.py 다음에 같은 곳에서 실행.
사용: NYCC_DIR=... python tools/score_ablation_nycc.py   (후보는 저장소 data/transfer_nycc/ablation/out_*.json)"""
import json, os, sys, pickle
import numpy as np, pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
D = os.environ.get("NYCC_DIR", "C:/project2602/data/transfer_nycc/")
RAW = D + "raw/big/"
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/data/transfer_nycc/ablation/"
SEED = 2602
CONDS = ["G0", "BASE", "FULL", "no_L1", "no_L1m", "no_L2", "no_L2a", "no_L3v", "no_D", "no_F"]

from sentence_transformers import SentenceTransformer
enc = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")
E_ = lambda t, b=128: enc.encode(t, batch_size=b, normalize_embeddings=True, show_progress_bar=False)


# --- train_taste_nycc_v2.py 와 같은 특징 ---
def obvious(ce, ref):
    cen = ref.mean(0); cen /= np.linalg.norm(cen)
    sim = ce @ ref.T
    sim[sim > 0.9999] = -1
    k = np.sort(sim, axis=1)[:, -20:].mean(1)
    return np.column_stack([ce @ cen, k])


def feats(caps, dtext, ref):
    ce = E_(caps); de = E_([dtext])[0]
    ln = np.log1p(pd.Series(caps).str.len().values)[:, None]
    return np.hstack([ce, ce * de, ln, obvious(ce, ref)]).astype(np.float32), ce


def dtext(j):
    return f"{j.get('location','')}. {j.get('canny','')} {j.get('uncanny','')}"


res2 = json.load(open(D + "taste_result_v2.json", encoding="utf-8"))
usable = res2["E_usable_as_scorer"]
M = pickle.load(open(D + "raw/taste_models_v2.pkl", "rb")); S, E = M["S"], M["E"]
desc = {j["contest_number"]: j for j in map(json.loads, open(RAW + "desc_test.jsonl", encoding="utf-8"))}
out = {c: json.load(open(REPO + f"out_{c}.json", encoding="utf-8")) for c in CONDS}
contests = [x["contest"] for x in json.load(open(REPO + "contests.json", encoding="utf-8"))]
print("채점기 사용 가능:", usable, "| 대회", len(contests), flush=True)

rows = []  # 회차 × 조건
for c in contests:
    hum = pd.read_csv(RAW + f"{c}.csv").dropna(subset=["caption"])
    ref = E_(hum.sample(min(700, len(hum)), random_state=SEED)["caption"].tolist())
    dt = dtext(desc[c])
    Xh, ceh = feats(hum["caption"].tolist(), dt, ref)
    eh = np.sort(E.predict(Xh))
    pct = lambda v: float(np.searchsorted(eh, v, side="right") / len(eh) * 100)
    for cond in CONDS:
        cands = next(x["cands"] for x in out[cond] if x["contest"] == c)
        caps = [str(x["cap"]) for x in cands]; keep = np.array([bool(x.get("keep")) for x in cands])
        X, ce = feats(caps, dt, ref)
        s, e = S.predict(X), E.predict(X)
        pool = np.where(keep)[0] if keep.any() else np.arange(len(caps))
        pick = pool[np.argmax(s[pool])] if cond != "G0" else 0
        sim = ce @ ce.T; n = len(caps)
        div = float(1 - sim[np.triu_indices(n, 1)].mean()) if n > 1 else np.nan
        near = int(((ce @ ceh.T).max(1) > 0.95).sum())
        rows.append(dict(contest=c, cond=cond, pick=caps[pick], pick_pct=pct(e[pick]),
                         pool_mean_pct=float(np.mean([pct(v) for v in e])), pool_max_pct=pct(e.max()),
                         diversity=div, keep_rate=float(keep.mean()), near_dup=near))
    print("  대회", c, len(hum), flush=True)

df = pd.DataFrame(rows)


def boot_diff(a, b, col, n=2000):
    x = df[df.cond == a].set_index("contest")[col]; y = df[df.cond == b].set_index("contest")[col]
    d = (x - y.reindex(x.index)).values; r = np.random.default_rng(SEED)
    bs = [d[r.integers(0, len(d), len(d))].mean() for _ in range(n)]
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return dict(diff=round(float(d.mean()), 2), ci=[round(float(lo), 2), round(float(hi), 2)], contributes=bool(lo > 0))


summ = df.groupby("cond")[["pick_pct", "pool_mean_pct", "pool_max_pct", "diversity", "keep_rate", "near_dup"]].mean().round(3).reindex(CONDS)
res = {"scorer_usable": usable, "n_contests": len(contests), "summary": summ.reset_index().to_dict("records")}
if not usable:  # 계획: 통과 못 하면 다양성·질적 비교만
    for k in res["summary"]:
        for m in ["pick_pct", "pool_mean_pct", "pool_max_pct"]:
            k.pop(m)
else:
    comps = [("FULL", "BASE"), ("BASE", "G0")] + [("FULL", x) for x in CONDS[3:]]
    res["comparisons"] = {f"{a} - {b}": boot_diff(a, b, "pick_pct") for a, b in comps}
    res["comparisons_pool_max"] = {f"{a} - {b}": boot_diff(a, b, "pool_max_pct") for a, b in comps}
res["picks"] = df[["contest", "cond", "pick"]].to_dict("records")
print(summ.to_string())
for k, v in res.get("comparisons", {}).items():
    print(f"{k}: {v}")
print("SCORE_JSON", json.dumps(res, ensure_ascii=False))
json.dump(res, open(D + "ablation_result.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
