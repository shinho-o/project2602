"""유형 테스트 2판(best-worst, 셋 중 고르기) 분석: Plackett-Luce + 사람 단위 부트스트랩.

분석 계획 수정 21, 21-2를 그대로 옮긴 스크립트다 (수정 21-3에서 군중 결과를 보기 전에 sha256으로 잠갔다).
의존성: numpy. Python 3.9+.

입력 CSV 열 (원래 시트 '유형 테스트 2' 탭과 같은 이름)
  세션, 짤, 왼쪽 조건, 가운데 조건, 오른쪽 조건, 가장 재밌음, 가장 별로, 말투 어색, 초, 경로 (+ 시각, 순서)
  가장 재밌음 = 조건 이름 또는 "0"(셋 다 재미없습니다), 가장 별로 = 조건 이름 또는 빈 칸("둘 다 비슷합니다")

제외 규칙 (수정 21, 21-2)
  1. 경로가 test인 세션, --exclude-sessions 파일에 적은 세션(연구자 본인)은 뺀다.
  2. 같은 세션이 같은 사진에 여러 번 답했으면 마지막 답만 쓴다. "마지막"은 파일(시트) 줄 순서로 정한다.
     시트는 받은 순서대로 줄을 덧붙이고, 시각 열은 "2026. 12. 1 오후 9:33:50" 꼴이라 문자열 정렬이 시간 순서와
     어긋나므로 쓰지 않는다 (수정 21-4).
  3. 성의 없는 응답: 세션의 문항 중앙 응답 시간(초)이 3 미만이거나, 15문항 이상 답했고 모든 문항에서
     같은 자리(왼쪽·가운데·오른쪽 중 하나)를 "가장 재밌음"으로 고른 세션. 주 분석에서 빼고 민감도 분석에서 넣는다.
     ("셋 다 재미없음"이 한 번이라도 있으면 "모두 같은 자리"가 아니다.)
  4. 경로 pumasi: 주 분석은 합쳐서, 민감도 분석으로 pumasi 제외·pumasi만.

순위로 읽는 법 (수정 21 "가장 재밌음 > 나머지 > 가장 별로")
  - 가장 재밌음 X, 가장 별로 Y  → 완전 순위 X > Z > Y (Z는 남은 하나). 선택 사건 두 개: {X,Y,Z}에서 X, {Z,Y}에서 Z
  - 가장 재밌음 X, 가장 별로 빈 칸("둘 다 비슷합니다") → X만 1위, 나머지 둘은 동순위. 선택 사건 하나: {X,Y,Z}에서 X
  - 가장 재밌음 "0"(셋 다 재미없습니다) → 순위 정보 없음. Plackett-Luce에서 빼고 "셋 다 재미없음 비율"로만 센다
    (이전 수정 17의 "둘 다 별로는 무승부가 아니라 제외하고 따로 셈"과 같은 처리)
  - 가장 별로가 가장 재밌음과 같거나 보여 준 셋에 없으면 가장 별로를 무시한다 (1위 정보만 쓴다)

모형
  Plackett-Luce 점수 w(조건)를 MM 알고리즘(Hunter 2004)으로 추정한다. 표본이 작을 때 한 조건이 한 번도
  뽑히지 않아 점수가 0으로 가는 것을 막으려고, 각 조건이 점수 1로 고정한 가상 기준 항목과 PRIOR(0.5)번 이기고
  PRIOR번 지는 가상 대결을 더한다 (점수를 1 쪽으로 약하게 당긴다). 보고하는 점수는 log w를 다섯 조건 평균 0으로 맞춘 값이다.

판정
  - 대비 K − P, J − K, J2 − J, J3 − J2 (log 점수 차). 사람(세션) 단위 부트스트랩 2,000회, 백분위 95% 구간.
    하한 > 0이면 "더 고른다", 상한 < 0이면 "덜 고른다", 그 밖은 "구분 안 됨".
  - "제일 좋은 것" = 점수 1위. 단 1위와 2위의 95% 구간이 겹치면 "구분 안 됨" (1위 − 2위 차의 구간도 함께 적는다).
  - 보조: 조건별 "말투 어색" 표시 비율(표시 수 / 보인 횟수), 조건별 "셋 다 재미없음" 비율(그 조건이 보인 문항 중
    셋 다 재미없음이 나온 비율), 전체 셋 다 재미없음 비율. 같은 부트스트랩 구간.

사용
  python analysis/pl_bootstrap.py analysis/fake_responses.csv --out analysis/pl_result_fake.json
  python analysis/pl_bootstrap.py <응답 CSV> --exclude-sessions <연구자 세션 id 파일> --out <결과 json>
"""
import argparse, csv, json, sys
import numpy as np

CONDS = ["P", "K", "J", "J2", "J3"]
CONTRASTS = [("K", "P"), ("J", "K"), ("J2", "J"), ("J3", "J2")]
PRIOR = 0.5
BOOT = 2000
SEED = 20261202
COLS = {"sid": "세션", "img": "짤", "l": "왼쪽 조건", "m": "가운데 조건", "r": "오른쪽 조건", "best": "가장 재밌음",
        "worst": "가장 별로", "awk": "말투 어색", "sec": "초", "path": "경로", "time": "시각"}


DROPPED = []  # 형식이 안 맞아 버린 줄 (파일 줄 번호, 이유)


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    out = []
    for n, r in enumerate(rows):
        g = lambda k: (r.get(COLS[k]) or "").strip()
        shown = [g("l"), g("m"), g("r")]
        if not all(c in CONDS for c in shown) or len(set(shown)) != 3:
            DROPPED.append((n + 2, "보여 준 조건 셋이 형식에 안 맞음"))
            continue
        try:
            sec = float(g("sec"))
        except ValueError:
            sec = float("nan")
        out.append({"n": n, "sid": g("sid"), "img": g("img"), "shown": shown, "best": g("best"), "worst": g("worst"),
                    "awk": [c for c in g("awk").split(",") if c in shown], "sec": sec, "path": g("path"), "time": g("time")})
    return out


def clean(rows, excluded):
    """제외 규칙 1, 2. 세션별 묶음과 세션별 성의 없음 여부를 돌려준다."""
    last = {}
    for r in sorted(rows, key=lambda r: r["n"]):  # 파일 줄 순서 = 받은 순서 (수정 21-4)
        if r["path"] == "test" or r["sid"] in excluded or not r["sid"]:
            continue
        last[(r["sid"], r["img"])] = r
    by = {}
    for r in sorted(last.values(), key=lambda r: r["n"]):
        by.setdefault(r["sid"], []).append(r)
    careless = {}
    for sid, rs in by.items():
        secs = [r["sec"] for r in rs if r["sec"] == r["sec"]]
        slow = bool(secs) and float(np.median(secs)) < 3
        pos = {r["shown"].index(r["best"]) if r["best"] in r["shown"] else -1 for r in rs}
        same = len(rs) >= 15 and len(pos) == 1 and -1 not in pos
        careless[sid] = slow or same
    return by, careless


def events(rs):
    """한 세션의 문항을 Plackett-Luce 선택 사건 (고른 조건, 선택지 집합) 목록으로."""
    ev = []
    for r in rs:
        b, w, s = r["best"], r["worst"], r["shown"]
        if b not in s:
            continue  # "0" = 셋 다 재미없음: 순위 정보 없음
        ev.append((b, tuple(s)))
        if w in s and w != b:
            z = [c for c in s if c not in (b, w)][0]
            ev.append((z, (z, w)))
    return ev


def to_arrays(ev_by_session):
    """세션별 사건을 같은 모양(고른 조건, 선택지 집합)끼리 묶는다.
    돌려주는 것: 세션 × 모양 개수 행렬 N, 모양마다 고른 조건 번호, 모양마다 선택지 마스크."""
    idx = {c: k for k, c in enumerate(CONDS)}
    pat = {}
    for ev in ev_by_session:
        for c, S in ev:
            pat.setdefault((c, tuple(sorted(S))), len(pat))
    N = np.zeros((len(ev_by_session), len(pat)))
    for si, ev in enumerate(ev_by_session):
        for c, S in ev:
            N[si, pat[(c, tuple(sorted(S)))]] += 1
    chosen = np.zeros(len(pat), dtype=int)
    mask = np.zeros((len(pat), len(CONDS)))
    for (c, S), j in pat.items():
        chosen[j] = idx[c]
        mask[j, [idx[x] for x in S]] = 1
    return N, chosen, mask


def fit_pl(chosen, mask, weight, start=None, iters=20000, tol=1e-8):
    """MM 알고리즘. weight는 사건마다의 가중치(부트스트랩에서 뽑힌 횟수). log 점수(평균 0)를 돌려준다.
    수렴 기준: 한 번 갱신에서 평균 0으로 맞춘 log 점수가 모두 tol보다 적게 움직이면 멈춘다."""
    K = len(CONDS)
    wins = np.bincount(chosen, weights=weight, minlength=K) + PRIOR
    w = np.ones(K) if start is None else np.exp(start)
    for _ in range(iters):
        denom = (weight / (mask @ w)) @ mask + 2 * PRIOR / (w + 1.0)
        new = wins / denom
        d = np.log(new) - np.log(w)
        done = np.max(np.abs(d - d.mean())) < tol  # 보고하는 값(평균 0으로 맞춘 log 점수)이 멈추면 끝
        w = new
        if done:
            break
    lw = np.log(w)
    return lw - lw.mean()


def counts(rs):
    """한 세션의 세는 값: 조건별 보인 횟수, 말투 어색 수, 셋 다 재미없음이 나온 문항 수, 그리고 문항 수, 셋 다 재미없음 수."""
    K = len(CONDS)
    v = np.zeros(3 * K + 2)
    for r in rs:
        is_none = r["best"] == "0"
        v[3 * K] += 1
        v[3 * K + 1] += is_none
        for c in r["shown"]:
            k = CONDS.index(c)
            v[k] += 1
            v[K + k] += c in r["awk"]
            v[2 * K + k] += is_none
    return v


def rates(total):
    """세션 counts의 합에서 조건별 말투 어색 비율, 조건별·전체 셋 다 재미없음 비율."""
    K = len(CONDS)
    seen = total[:K]
    with np.errstate(invalid="ignore", divide="ignore"):
        return {"awk": total[K:2 * K] / seen, "none_by_cond": total[2 * K:3 * K] / seen,
                "none_all": np.array([total[3 * K + 1] / total[3 * K] if total[3 * K] else np.nan])}


def ci(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))] if len(x) else [None, None]


def verdict(lo, hi):
    if lo is None:
        return "계산 못 함"
    return "더 고른다" if lo > 0 else ("덜 고른다" if hi < 0 else "구분 안 됨")


def analyse(by, sids, boot, seed):
    rs_list = [by[s] for s in sids]
    ev = [events(rs) for rs in rs_list]
    N, chosen, mask = to_arrays(ev)
    if len(chosen) == 0:
        return {"sessions": len(sids), "error": "순위 정보가 있는 문항이 없다"}
    est = fit_pl(chosen, mask, N.sum(0))
    C = np.array([counts(rs) for rs in rs_list])
    rt = rates(C.sum(0))
    rng = np.random.default_rng(seed)
    B = np.zeros((boot, len(CONDS)))
    RB = {k: np.zeros((boot, len(v))) for k, v in rt.items()}
    for b in range(boot):
        pick = rng.integers(0, len(sids), len(sids))
        cnt = np.bincount(pick, minlength=len(sids)).astype(float)
        wgt = cnt @ N
        B[b] = fit_pl(chosen, mask, wgt, start=est) if wgt.sum() > 0 else np.nan
        rb = rates(cnt @ C)
        for k in RB:
            RB[k][b] = rb[k]
    score = {c: {"log_worth": float(est[k]), "ci95": ci(B[:, k])} for k, c in enumerate(CONDS)}
    con = {}
    for a, b in CONTRASTS:
        ia, ib = CONDS.index(a), CONDS.index(b)
        lo, hi = ci(B[:, ia] - B[:, ib])
        con[f"{a} - {b}"] = {"est": float(est[ia] - est[ib]), "ci95": [lo, hi], "verdict": verdict(lo, hi)}
    order = list(np.argsort(-est))
    i1, i2 = order[0], order[1]
    c1, c2 = score[CONDS[i1]]["ci95"], score[CONDS[i2]]["ci95"]
    overlap = c1[0] <= c2[1] and c2[0] <= c1[1]
    lo, hi = ci(B[:, i1] - B[:, i2])
    top = {"first": CONDS[i1], "second": CONDS[i2], "intervals_overlap": bool(overlap),
           "verdict": "구분 안 됨" if overlap else f"{CONDS[i1]}이(가) 1위", "diff_ci95": [lo, hi]}
    aux = {"말투 어색 비율": {c: {"rate": float(rt["awk"][k]), "ci95": ci(RB["awk"][:, k])} for k, c in enumerate(CONDS)},
           "셋 다 재미없음 비율 (그 조건이 보인 문항 중)": {c: {"rate": float(rt["none_by_cond"][k]), "ci95": ci(RB["none_by_cond"][:, k])}
                                              for k, c in enumerate(CONDS)},
           "셋 다 재미없음 비율 (전체)": {"rate": float(rt["none_all"][0]), "ci95": ci(RB["none_all"][:, 0])}}
    n_items = sum(len(rs) for rs in rs_list)
    n_none = sum(r["best"] == "0" for rs in rs_list for r in rs)
    n_full = sum(1 for rs in rs_list for r in rs if r["best"] in r["shown"] and r["worst"] in r["shown"] and r["worst"] != r["best"])
    return {"sessions": len(sids), "items": n_items, "items_none": n_none, "items_full_rank": n_full,
            "items_top_only": n_items - n_none - n_full, "choice_events": int(N.sum()),
            "score": score, "contrasts": con, "top": top, "aux": aux}


def main():
    ap = argparse.ArgumentParser(description="유형 테스트 2판 Plackett-Luce + 사람 단위 부트스트랩 (수정 21, 21-2, 21-3)")
    ap.add_argument("csv")
    ap.add_argument("--exclude-sessions", help="뺄 세션 id 파일 (한 줄에 하나, 연구자 본인 세션)")
    ap.add_argument("--boot", type=int, default=BOOT)
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--out", help="결과 json 경로")
    a = ap.parse_args()
    excluded = set()
    if a.exclude_sessions:
        with open(a.exclude_sessions, encoding="utf-8") as f:
            excluded = {x.strip() for x in f if x.strip() and not x.startswith("#")}
    rows = read_rows(a.csv)
    by, careless = clean(rows, excluded)
    path = {s: (rs[-1]["path"] if rs else "") for s, rs in by.items()}
    all_s = sorted(by)
    main_s = [s for s in all_s if not careless[s]]
    plans = {
        "주 분석 (성의 없는 세션 제외, 경로 합침)": main_s,
        "민감도: 성의 없는 세션 포함": all_s,
        "민감도: pumasi 제외": [s for s in main_s if path[s] != "pumasi"],
        "민감도: pumasi만": [s for s in main_s if path[s] == "pumasi"],
    }
    if DROPPED:
        print(f"형식이 안 맞아 버린 줄 {len(DROPPED)}개: {DROPPED[:10]}", file=sys.stderr)
    res = {"input_rows": len(rows), "dropped_rows": len(DROPPED), "dropped_examples": DROPPED[:20], "excluded_sessions_listed": len(excluded),
           "careless_sessions": sorted(s for s in all_s if careless[s]), "boot": a.boot, "seed": a.seed, "prior": PRIOR,
           "analyses": {}}
    for name, sids in plans.items():
        res["analyses"][name] = analyse(by, sids, a.boot, a.seed) if sids else {"sessions": 0}
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
    m = res["analyses"]["주 분석 (성의 없는 세션 제외, 경로 합침)"]
    print(f"응답 {len(rows)}줄, 세션 {len(all_s)}개 (성의 없음 {len(res['careless_sessions'])}개 제외 → 주 분석 {len(main_s)}개)")
    if "score" not in m:
        print(m.get("error", "분석할 세션이 없다"))
        return
    print(f"문항 {m['items']} (완전 순위 {m['items_full_rank']}, 1위만 {m['items_top_only']}, 셋 다 재미없음 {m['items_none']})")
    for c in CONDS:
        s = m["score"][c]
        print(f"  {c:3s} log 점수 {s['log_worth']:+.3f}  [{s['ci95'][0]:+.3f}, {s['ci95'][1]:+.3f}]")
    for k, v in m["contrasts"].items():
        print(f"  {k:8s} {v['est']:+.3f}  [{v['ci95'][0]:+.3f}, {v['ci95'][1]:+.3f}]  {v['verdict']}")
    t = m["top"]
    print(f"  1위 {t['first']}, 2위 {t['second']}: {t['verdict']}")
    for name, s in res["analyses"].items():
        if name.startswith("민감도") and "contrasts" in s:
            print(f"{name}: 세션 {s['sessions']}개, " + ", ".join(f"{k} {v['verdict']}" for k, v in s["contrasts"].items()))
    if a.out:
        print(f"저장: {a.out}")


if __name__ == "__main__":
    sys.exit(main())
