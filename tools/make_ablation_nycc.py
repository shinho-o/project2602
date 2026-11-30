"""층 하나씩 빼 보기 실험 폴더·지시문 만들기 (data/transfer_nycc/ablation_plan.md). 사용: python tools/make_ablation_nycc.py"""
import os, shutil, json
ROOT = "C:/project2602/"
L = ROOT + "harness/layers/"
FILES = {"L0": L + "L0_skeleton.md", "L1": L + "L1_principles.md", "L1m": L + "L1m/cartoon.md",
         "L2": L + "nycc/L2_us_frames.md", "L2a": L + "nycc/L2a_audience.md", "L3v": L + "nycc/L3v_voice.md",
         "D": L + "D/operators.md", "F": L + "F/checks.md"}
STEP = {
    "L1m": "cartoon.md(이 매체의 특징)를 읽고 만화에서 어긋남이 어디서 오는지 염두에 둔다",
    "L0": "L0_skeleton.md의 골격대로, 만화의 가장 큰 어긋남을 하나 정한다",
    "L1": "L1_principles.md에서 그 어긋남에 맞는 원리를 1~2개 고른다",
    "L2": "L2_us_frames.md에서 고른 원리의 절만 열어, 열쇠 단서가 이 만화에 실제로 있는 틀을 찾는다" + "{l1}",
    "L2a": "L2a_audience.md를 보고, 이 대회 청중이 1초 안에 아는 틀만 남긴다",
    "D": "operators.md의 연산으로 키워드를 20개 이상 퍼뜨린다 (이 단계에서는 거르지 않는다)",
    "L3v": "후보를 L3v_voice.md의 목소리 규칙으로 쓴다",
    "F": "checks.md에 걸리는 후보는 keep을 false로 표시한다",
}
ORDER = ["L1m", "L0", "L1", "L2", "L2a", "D", "L3v", "F"]
HEAD = """# 할 일: 뉴요커 만화 캡션 대회용 캡션 후보 쓰기

contests.json에 만화 {n}개가 있다 (그림 대신 장면 설명: scene, description, uncanny). 미국 잡지 뉴요커의 주간 캡션 대회처럼, 독자들이 가장 웃기다고 평가할 영어 캡션을 쓴다.
"""
TAIL = """
만화마다 **서로 다른 후보 20개**를 영어로 쓴다 (같은 농담을 말만 바꾼 것은 하나로 친다). 모든 만화에 답한다.

출력: out/cands.json, 다른 파일은 만들지 않는다.
[{{"contest": <번호>, "cands": [{{"cap": "<영어 캡션>", "keep": true 또는 false{pfield}}}, ... 20개]}}]
"""
G0 = """# 할 일: 뉴요커 만화 캡션 쓰기

contests.json에 만화 {n}개가 있다 (그림 대신 장면 설명). 미국 잡지 뉴요커의 주간 캡션 대회처럼, 독자들이 가장 웃기다고 평가할 영어 캡션을 만화마다 1개 쓴다. 모든 만화에 답한다.

출력: out/cands.json, 다른 파일은 만들지 않는다.
[{{"contest": <번호>, "cands": [{{"cap": "<영어 캡션>", "keep": true}}]}}]
"""


def task(layers, n):
    if layers is None:
        return G0.format(n=n)
    if not layers:
        return HEAD.format(n=n) + TAIL.format(pfield="")
    s = HEAD.format(n=n) + "\n이 폴더의 층 파일을 쓴다. 만화마다 다음 순서로 생각한다:\n"
    k = 1
    for x in ORDER:
        if x in layers:
            st = STEP[x].replace("{l1}", "" if "L1" in layers else " (원리를 고르지 않았으므로 어긋남에 맞는 절을 직접 찾는다)")
            s += f"{k}. {st}\n"; k += 1
    if "F" not in layers:
        s += "(keep은 모두 true로 둔다)\n"
    return s + TAIL.format(pfield=', "principle": "<원리 번호 또는 없음>"' if "L1" in layers else "")


ALL = list(FILES)
CONDS = {"G0": None, "BASE": [], "FULL": ALL}
for x in ["L1", "L1m", "L2", "L2a", "L3v", "D", "F"]:
    CONDS["no_" + x] = [y for y in ALL if y != x]
if __name__ == "__main__":
    B = os.environ["LOCALAPPDATA"] + "/Temp/nycc_abl/"
    prob = ROOT + "data/transfer_nycc/ablation/contests.json"
    n = len(json.load(open(prob, encoding="utf-8")))
    for c, lay in CONDS.items():
        d = B + c + "/"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d + "out")
        shutil.copy(prob, d)
        for x in (lay or []):
            shutil.copy(FILES[x], d)
        t = task(lay, n)
        open(d + "TASK.md", "w", encoding="utf-8").write(t)
        open(ROOT + f"data/transfer_nycc/ablation/task_{c}.md", "w", encoding="utf-8").write(t)
        print(c, sorted(os.listdir(d)))
