"""뉴요커 취향 모델 (data/transfer_nycc/taste_plan.md 대로). 사용: python tools/train_taste_nycc.py"""
import json, os, sys, random, pickle
import numpy as np, pandas as pd
from sklearn.linear_model import Ridge
from scipy.stats import spearmanr
sys.stdout.reconfigure(encoding="utf-8")
D = "C:/project2602/data/transfer_nycc/"
RAW = D + "raw/big/"
SEED = 2602
rng = random.Random(SEED)


def desc(split):
    return {j["contest_number"]: j for j in map(json.loads, open(RAW + f"desc_{split}.jsonl", encoding="utf-8"))}


SPL = {s: desc(s) for s in ["train", "validation", "test"]}


def load(c, sample=True):
    p = RAW + f"{c}.csv"
    if not os.path.exists(p):
        return None
    df = pd.read_csv(p)
    df = df[df["votes"] >= 20].dropna(subset=["caption"]).reset_index(drop=True)
    if len(df) < 50:
        return None
    df["z"] = (df["mean"] - df["mean"].mean()) / df["mean"].std()
    if sample:
        top = df.nlargest(100, "mean")
        rest = df.drop(top.index)
        rest = rest.sample(min(700, len(rest)), random_state=SEED)
        df = pd.concat([top, rest]).reset_index(drop=True)
    df["contest"] = c
    return df


from sentence_transformers import SentenceTransformer
enc = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def feats(df, dtext):
    ce = enc.encode(df["caption"].tolist(), batch_size=256, normalize_embeddings=True, show_progress_bar=False)
    de = enc.encode([dtext], normalize_embeddings=True)[0]
    ln = np.log1p(df["caption"].str.len().values)[:, None]
    return np.hstack([ce, ce * de, ln])


def dtext(j):
    return f"{j.get('location','')}. {j.get('canny','')} {j.get('uncanny','')}"


def build(split, contests, sample=True):
    X, y, g, rows = [], [], [], []
    for c in contests:
        df = load(c, sample)
        if df is None:
            continue
        X.append(feats(df, dtext(SPL[split][c]))); y.append(df["z"].values); g += [c] * len(df); rows.append(df)
    return np.vstack(X), np.concatenate(y), np.array(g), pd.concat(rows).reset_index(drop=True)


def pair_acc(score, df, n=1000, seed=SEED):
    r = np.random.default_rng(seed); per = {}
    for c, idx in df.groupby("contest").indices.items():
        m = df["mean"].values[idx]; s = score[idx]; ok = []
        while len(ok) < n:
            i, j = r.integers(0, len(idx), 2)
            if abs(m[i] - m[j]) >= 0.2:
                ok.append((s[i] > s[j]) == (m[i] > m[j]))
        per[c] = np.mean(ok)
    return per


def boot(per, n=2000):
    v = np.array(list(per.values())); r = np.random.default_rng(SEED)
    return np.percentile([v[r.integers(0, len(v), len(v))].mean() for _ in range(n)], [2.5, 97.5])


tr = sorted(SPL["train"]); trS = [c for c in tr if c % 2 == 0]; trE = [c for c in tr if c % 2 == 1]
print("학습 데이터 만드는 중...", flush=True)
XS, yS, _, _ = build("train", trS); XE, yE, _, _ = build("train", trE)
Xv, yv, gv, dv = build("validation", sorted(SPL["validation"]))
print(f"S {len(yS)}행 / E {len(yE)}행 / 검증 {len(yv)}행", flush=True)
best = {}
for name, X, y in [("S", XS, yS), ("E", XE, yE)]:
    res = {}
    for a in [1, 10, 100, 1000]:
        m = Ridge(alpha=a).fit(X, y)
        res[a] = np.mean(list(pair_acc(m.predict(Xv), dv, n=300).values()))
    a = max(res, key=res.get); best[name] = (a, Ridge(alpha=a).fit(X, y))
    print(f"{name}: 검증 짝 정확도 {res} → alpha {a}", flush=True)
# 글자 수 기준선
lenm = Ridge(alpha=1).fit(XE[:, -1:], yE)

Xt, yt, gt, dt = build("test", sorted(SPL["test"]), sample=False)
out = {"n_test_contests": int(len(set(gt))), "n_test_captions": int(len(yt))}
for name, mdl in [("E", best["E"][1]), ("S", best["S"][1])]:
    s = mdl.predict(Xt); per = pair_acc(s, dt); lo, hi = boot(per)
    rho = np.mean([spearmanr(s[idx], dt["mean"].values[idx]).correlation for idx in dt.groupby("contest").indices.values()])
    out[name] = dict(alpha=best[name][0], pair_acc=round(float(np.mean(list(per.values()))), 3), ci=[round(lo, 3), round(hi, 3)], spearman=round(float(rho), 3))
    print(f"시험 {name}: 짝 정확도 {out[name]['pair_acc']} (95% {lo:.3f}~{hi:.3f}), 스피어만 {rho:.3f}", flush=True)
s = lenm.predict(Xt[:, -1:]); per = pair_acc(s, dt); lo, hi = boot(per)
out["length_only"] = dict(pair_acc=round(float(np.mean(list(per.values()))), 3), ci=[round(lo, 3), round(hi, 3)])
print(f"시험 글자 수만: {out['length_only']}", flush=True)
out["E_usable_as_scorer"] = bool(out["E"]["ci"][0] > 0.60)
print("채점기 사용 조건(하한 > 0.60):", out["E_usable_as_scorer"])
json.dump(out, open(D + "taste_result.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
pickle.dump({"S": best["S"][1], "E": best["E"][1]}, open(D + "raw/taste_models.pkl", "wb"))
