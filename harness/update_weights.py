"""응답 데이터로 짤 유형별 전략 가중치를 갱신한다 (톰슨 샘플링용 베타 분포).

사용: python harness/update_weights.py responses.csv images.csv
- responses.csv: 시트 `응답` 탭을 CSV로 저장한 것 (열: 짤, 고른 전략, 제시 순서(전략))
- images.csv: 시트 `짤` 탭을 CSV로 저장한 것 (열: 짤 ID, 유형)
결과: harness/weights.json

규칙
- 한 번 제시될 때마다 그 제목의 전략은 "시도" 1회
- 뽑힌 전략은 "승리" 1회. "다 노잼"이면 제시된 전략 모두 승리 없음
- 가중치 = Beta(1 + 승리, 1 + 시도 - 승리)의 평균. 생성할 때는 이 분포에서 샘플링해서 고른다
- 탐색 하한선: 어떤 전략도 가중치 0.05 아래로 내려가지 않게 한다 (한 전략으로 쏠려 정체되는 것 방지)
"""
import csv
import json
import os
import sys
from collections import defaultdict

FLOOR = 0.05
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "weights.json")


def main(resp_path, img_path):
    with open(img_path, encoding="utf-8") as f:
        img_type = {r["짤 ID"]: r["유형"] for r in csv.DictReader(f)}
    trials = defaultdict(lambda: defaultdict(int))
    wins = defaultdict(lambda: defaultdict(int))
    with open(resp_path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t = img_type.get(r["짤"], "기타")
            shown = [s for s in r["제시 순서(전략)"].split(",") if s]
            for s in shown:
                trials[t][s] += 1
            if r["고른 전략"] and r["고른 전략"] != "NONE":
                wins[t][r["고른 전략"]] += 1
    weights = {}
    for t in trials:
        w = {s: (1 + wins[t][s]) / (2 + trials[t][s]) for s in trials[t]}
        w = {s: max(v, FLOOR) for s, v in w.items()}
        weights[t] = {
            "weights": dict(sorted(w.items(), key=lambda x: -x[1])),
            "trials": dict(trials[t]),
            "wins": dict(wins[t]),
        }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(weights, f, ensure_ascii=False, indent=2)
    print(json.dumps(weights, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
