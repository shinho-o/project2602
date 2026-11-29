"""유머 감각 판정기 v1 (data/judge_v1_plan.md 대로).
사용: python tools/train_judge.py <스냅샷.json>
"""
import csv, json, re, sys, random
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

sys.stdout.reconfigure(encoding="utf-8")
ROOT = "C:/project2602/"
SEED = 2602
MODEL = "jhgan/ko-sroberta-multitask"

# ---- 학습 데이터 ----
scene, pos = {}, []  # pos: (img, cap)
for sub in ["legend_kr", "legend_kr2"]:
    for r in csv.DictReader(open(ROOT + f"images/{sub}/sources.csv", encoding="utf-8-sig")):
        scene[r["id"]] = r.get("scene", "")
        if r.get("exclude"):
            continue
        c = r["caption"].strip()
        if len(c) >= 2:
            pos.append((r["id"], c))
for r in csv.DictReader(open(ROOT + "images/masterpiece/sources.csv", encoding="utf-8-sig")):
    if r["file"] and not r["note"].startswith("제외") and r["caption_ko"].strip():
        pos.append((r["file"].split(".")[0], r["caption_ko"].strip()))
for r in csv.DictReader(open(ROOT + "images/internet/sources.csv", encoding="utf-8-sig")):
    scene[r["file"].split(".")[0]] = r.get("why_funny", "")

neg = []
for f in ["v7N_candidates.json", "v7bN_candidates.json"]:
    for o in json.load(open(ROOT + "data/" + f, encoding="utf-8")):
        neg += [(o["img"], c["cap"]) for c in o["cands"]]
for f in ["v7B_captions.json", "v7bB_captions.json"]:
    neg += [(o["img"], o["cap"]) for o in json.load(open(ROOT + "data/" + f, encoding="utf-8"))]

imgs = sorted({i for i, _ in pos + neg})
random.Random(SEED).shuffle(imgs)
test_imgs = set(imgs[: len(imgs) // 5])
print(f"사람(웃김 쪽) {len(pos)}개, AI(별로 쪽) {len(neg)}개, 사진 {len(imgs)}장 (시험 {len(test_imgs)})")

from sentence_transformers import SentenceTransformer
enc = SentenceTransformer(MODEL)

def text(img, cap, mode):
    return cap if mode == "a" else f"{scene.get(img, '')} [제목] {cap}"

def embed(rows, mode):
    return enc.encode([text(i, c, mode) for i, c in rows], batch_size=64, normalize_embeddings=True)

# ---- E2 데이터: 군중 투표 ----
snap = json.load(open(sys.argv[1], encoding="utf-8"))["v3 응답"]["values"]
H = snap[0]
R = [dict(zip(H, r + [""] * (len(H) - len(r)))) for r in snap[1:]]
R = [r for r in R if r["심사자"] != "test" and "8nikonde" not in r["심사자"]]
last = {}
for r in R:  # 같은 세션·같은 제목은 마지막 답
    last[(r["세션"], r["제목 ID"])] = r
R = [r for r in last.values() if not re.match(r"^(A8\d\d|A9\d\d|H\d|Z\d)", r["제목 ID"])]
E2 = [(r["짤"], r["제목"]) for r in R]
y2 = np.array([r["평가"] == "웃김" for r in R], int)
sess = np.array([r["세션"] for r in R])
print(f"E2: AI 제목 평가 {len(R)}개, 웃김 {y2.sum()}개, 세션 {len(set(sess))}개")

def boot_auc(y, s, groups, n=2000):
    rng = np.random.default_rng(SEED)
    g = np.unique(groups); idx = {k: np.where(groups == k)[0] for k in g}
    out = []
    for _ in range(n):
        ii = np.concatenate([idx[k] for k in rng.choice(g, len(g))])
        if 0 < y[ii].sum() < len(ii):
            out.append(roc_auc_score(y[ii], s[ii]))
    return np.percentile(out, [2.5, 97.5])

res = {}
for mode in ["a", "b"]:
    rows = pos + neg
    X = embed(rows, mode); y = np.array([1] * len(pos) + [0] * len(neg))
    tr = np.array([i not in test_imgs for i, _ in rows])
    clf = LogisticRegression(C=1.0, class_weight="balanced", max_iter=2000).fit(X[tr], y[tr])
    e1 = roc_auc_score(y[~tr], clf.predict_proba(X[~tr])[:, 1])
    clf = LogisticRegression(C=1.0, class_weight="balanced", max_iter=2000).fit(X, y)  # 전체로 다시 학습
    s2 = clf.predict_proba(embed(E2, mode))[:, 1]
    e2 = roc_auc_score(y2, s2); lo, hi = boot_auc(y2, s2, sess)
    m = sess != "f6m298n9"
    e2x = roc_auc_score(y2[m], s2[m]) if 0 < y2[m].sum() < m.sum() else float("nan")
    res[mode] = dict(E1=round(e1, 3), E2=round(e2, 3), E2_CI=[round(lo, 3), round(hi, 3)], E2_no_f6m=round(e2x, 3))
    print(f"[{mode}] E1 {e1:.3f} | E2 {e2:.3f} (95% {lo:.3f}~{hi:.3f}) | f6m298n9 빼면 {e2x:.3f}")
    top = np.argsort(-s2)
    seen = []
    for k in top:
        if E2[k][1] not in seen:
            seen.append(E2[k][1])
        if len(seen) == 8: break
    print("  점수 높은 AI 제목:", " / ".join(seen))
json.dump(res, open(ROOT + "data/judge_v1_result.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
