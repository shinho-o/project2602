"""조건 J2: J와 같은 발상·다리(s4_keep.json)에서 말투 단계만 바꿔 다시 다듬고 고른다.
바뀐 점: 제목 자리 말투(사진 속 인물의 대사·극화체), 예시는 사람 제목학원 레전드, 명사형 끝맺음·이유 설명 꼴 차단.
사용: python tools/joker_J2.py  산출 data/joker_J/J2_*.json"""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import joker_pipeline as jp
OUT = jp.OUT
LEG = json.load(open(os.path.join(jp.ROOT, "data/joker_J/legend_examples_80.json"), encoding="utf-8"))
TONE2 = ("제목 자리 말투: 짤 제목은 구경꾼의 보고가 아니라 사진 속 누군가가 지금 하는 말(대사)이거나, 그 장면을 한 컷 만화처럼 보여 주는 한 줄이다. "
         "legend.json은 사람들이 웃은 실제 제목학원 명작이다(다른 사진, 베끼지 말고 말투·박자만): 대사체, 만화·더빙·사극 같은 극화 말투, '~했다' 같은 담담한 서술이 많다. "
         "금지: '~임' '~함' '~음' '~옴' '~됨' '~중' 같은 명사형 끝맺음, '~한 이유', '~라서 ~함'처럼 웃음 포인트를 설명하는 꼴, ~습니다·~네요·~군요 같은 AI 존댓말(인물 대사로 자연스러운 존댓말은 됨), 마침표·느낌표 끝. "
         "짧게, 웃긴 단어나 반전은 끝에.")
BLOCK2 = jp.BLOCK + [r"(임|함|됨|옴|음|중)$", r"이유\b", r"한 이유", r"라서 .*(함|임)$"]

def polish(keep):
    task = ("# ⑤' 말투 다듬기 (제목 자리)\nkeep.json에 사진마다 후보가 있다(각 후보의 bridge·pivot이 웃음의 핵심). 사진(photos/)을 보고 후보마다 "
            "**웃음의 핵심(두 틀이 만나는 점)은 그대로 두고 말을 새로 써라.** 문장 구조를 통째로 바꿔도 된다.\n" + TONE2 +
            "\n수위: 보통(가벼운 욕·까기 허용). 집단 비하·실존 개인 저격·미성년 성적 내용 금지.\n"
            "출력 out/s5.json: {\"fr_001\": [{\"line\": \"새 문장\", \"bridge\": \"...\"}], ...} 사진 전부, 후보 수 그대로")
    res = {}
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda kc: jp.run_session(f"j2s5_{kc[0]}", task, {"keep.json": {i: keep[i] for i in kc[1]}, "legend.json": LEG}, "s5.json", kc[1]),
                        enumerate(jp.chunks(jp.IMGS, 3))):
            res.update(r)
    raw = sum(len(v) for v in res.values())
    for i in res:
        res[i] = [dict(x, line=re.sub(r"[.!]+$", "", x.get("line", "").strip())) for x in res[i]]
        res[i] = [x for x in res[i] if x["line"] and not any(re.search(b, x["line"]) for b in BLOCK2)]
    print("J2 polish raw", raw, "kept", sum(len(v) for v in res.values()), flush=True)
    json.dump(res, open(OUT + "/J2_s5.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return res

def pick(s5):
    task = ("# ⑥ 고르기\ns5.json에 사진마다 다듬은 후보가 있다. 사진(photos/)을 보고 처음 보는 한국 20대가 소리 내 웃을 짤 제목 1개를 골라라. "
            "한 방이 큰 것, 사진을 보자마자 연결되는 것, 사람이 쓴 것 같은 말투(설명조·AI 말투 감점).\n"
            "출력 out/s6.json: {\"fr_001\": {\"i\": 순번(0부터), \"why\": \"한 줄\"}, ...} 사진 전부")
    res = {}
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda kc: jp.run_session(f"j2s6_{kc[0]}", task, {"s5.json": {i: s5.get(i, []) for i in kc[1]}}, "s6.json", kc[1]),
                        enumerate(jp.chunks(jp.IMGS, 3))):
            res.update(r)
    out = {}
    for i in jp.IMGS:
        c = s5.get(i, []); k = res.get(i, {}).get("i", 0)
        if c:
            x = c[min(int(k), len(c) - 1)]; out[i] = {"cap": x["line"], "bridge": x.get("bridge", ""), "why": res.get(i, {}).get("why", "")}
    json.dump(out, open(OUT + "/J2_pick.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return out

if __name__ == "__main__":
    keep = json.load(open(OUT + "/s4_keep.json", encoding="utf-8"))
    s5 = json.load(open(OUT + "/J2_s5.json", encoding="utf-8")) if os.path.exists(OUT + "/J2_s5.json") else polish(keep)
    p = pick(s5); print("J2 picks", len(p), flush=True)
