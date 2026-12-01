"""조건 J3: 생각과 말 나누기. J와 같은 발상(s2) + 말투 렌즈 1개 추가 → 다리 단계는 문장 없이 메모(두 틀 + 만나는 점)만
→ 말은 마지막 층에서 처음 씀(J2와 같은 제목 말투 기준·명작 예시) → 규칙 필터(명사형·설명 꼴·뻔한 반응 겹침) → 고르기.
사용: python tools/joker_J3.py  산출 data/joker_J/J3_*.json (단계별 저장, 끊기면 이어서)"""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import joker_pipeline as jp
import joker_J2 as j2
OUT = jp.OUT
def _load(n):
    p = os.path.join(OUT, n); return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None
def _save(n, o):
    json.dump(o, open(os.path.join(OUT, n), "w", encoding="utf-8"), ensure_ascii=False, indent=1); return o

def tone_lens(s1):
    task = ("# ② 발상: \"말투 바꾸기\" 렌즈만 가진 발상가\ns1.json의 뻔한 반응(obvious)이나 사진(photos/) 속 상황을, 말투만 바꿔서 웃기게 만든다: "
            "사극체, 만화·외화 더빙체, 뉴스·다큐 내레이션, 엄마 잔소리, 군대 보고, 회사 결재, 게임 시스템 메시지, 공문 등. 내용은 뻔해도 되고 말투가 웃음이다.\n"
            "사진마다 5개. 짧게.\n출력 out/s2.json: {\"fr_001\": [\"...\", 5개], ...} 사진 전부")
    r = jp.run_session("j3_tonelens", task, {"s1.json": s1}, "s2.json", jp.IMGS)
    return {i: [{"lens": "말투 바꾸기", "x": x} for x in v] for i, v in r.items()}

def memo_bridge(s1, s2):
    task = ("# ③ 다리 놓기 (메모만)\ns2.json에는 사진마다 서로 다른 렌즈에서 동시에 떠오른 발상들이 있다. 사진(photos/)을 보고, 서로 다른 렌즈의 발상 2~3개를 묶어 "
            "둘(셋)이 만나는 한 점을 찾아라. 다리 종류: 닮음 / 원인 / 순간 감정 / 다음 장면 / 관계 뒤집기 / 격 낙차 / 태연한 정상화 / 소리·말장난 / 까기 / 받아치기 / 과장 / 자기비하 / 맥락 비틀기 / 말투 낙차.\n"
            "**완성된 문장을 쓰지 마라.** 메모만: 틀 A, 틀 B, 만나는 점, 누가 말하나(사진 속 누구 또는 구경꾼), 웃음 포인트를 키워드로. "
            "무심한 한마디·말투 바꾸기 렌즈의 좋은 발상은 원문을 seed로 그대로 붙여도 됨.\n사진마다 8개.\n"
            "출력 out/s3.json: {\"fr_001\": [{\"A\": \"...\", \"B\": \"...\", \"pivot\": \"...\", \"speaker\": \"...\", \"bridge\": \"...\", \"seed\": \"선택\"}], ...} 사진 전부")
    res = {}
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda kc: jp.run_session(f"j3s3_{kc[0]}", task, {"s2.json": {i: s2[i] for i in kc[1]}, "s1.json": {i: s1.get(i, {}) for i in kc[1]}}, "s3.json", kc[1]),
                        enumerate(jp.chunks(jp.IMGS, 3))):
            res.update(r)
    return res

def write(memos):
    task = ("# ⑤ 말로 옮기기 (제목 자리)\nmemo.json에 사진마다 웃음 설계 메모가 있다(틀 A·B, 만나는 점, 말하는 사람). 사진(photos/)을 보고 메모마다 짤 제목 한 줄을 처음으로 써라. "
            "만나는 점을 설명하지 말고, 말하는 사람이 그 순간 할 법한 말이나 한 컷 만화 같은 한 줄로 보여 줘라.\n" + j2.TONE2 +
            "\n수위: 보통(가벼운 욕·까기 허용). 집단 비하·실존 개인 저격·미성년 성적 내용 금지.\n"
            "출력 out/s5.json: {\"fr_001\": [{\"line\": \"제목\", \"bridge\": \"...\"}], ...} 사진 전부, 메모 수 그대로")
    res = {}
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda kc: jp.run_session(f"j3s5_{kc[0]}", task, {"memo.json": {i: memos.get(i, []) for i in kc[1]}, "legend.json": j2.LEG}, "s5.json", kc[1]),
                        enumerate(jp.chunks(jp.IMGS, 3))):
            res.update(r)
    return res

def rule_filter(s5, s1):
    out = {}; raw = 0
    for i, xs in s5.items():
        base = s1.get(i, {}).get("obvious", []) + list(jp.POOL.get(i, {}).values())
        keep = []
        for x in xs:
            raw += 1; l = re.sub(r"[.!]+$", "", x.get("line", "").strip())
            if not l or any(re.search(b, l) for b in j2.BLOCK2): continue
            if max([jp.sim(l, o) for o in base] + [0]) >= 0.5: continue
            keep.append(dict(x, line=l))
        out[i] = keep
    print("J3 filter", raw, "->", sum(len(v) for v in out.values()), flush=True); return out

if __name__ == "__main__":
    s1 = _load("s1.json"); s2 = _load("s2.json")
    tl = _load("J3_tonelens.json") or _save("J3_tonelens.json", tone_lens(s1)); print("tone lens", sum(len(v) for v in tl.values()), flush=True)
    s2b = {i: s2.get(i, []) + tl.get(i, []) for i in jp.IMGS}
    memos = _load("J3_memo.json") or _save("J3_memo.json", memo_bridge(s1, s2b)); print("memos", sum(len(v) for v in memos.values()), flush=True)
    s5 = _load("J3_s5.json") or _save("J3_s5.json", write(memos))
    keep = _save("J3_keep.json", rule_filter(s5, s1))
    pick = _load("J3_pick.json")
    if not pick:
        task = ("# ⑥ 고르기\ns5.json에 사진마다 후보가 있다. 사진(photos/)을 보고 처음 보는 한국 20대가 소리 내 웃을 짤 제목 1개를 골라라. "
                "한 방이 큰 것, 사진을 보자마자 연결되는 것, 사람이 쓴 것 같은 말투(설명조·AI 말투 감점).\n"
                "출력 out/s6.json: {\"fr_001\": {\"i\": 순번(0부터), \"why\": \"한 줄\"}, ...} 사진 전부")
        res = {}
        with ThreadPoolExecutor(3) as ex:
            for r in ex.map(lambda kc: jp.run_session(f"j3s6_{kc[0]}", task, {"s5.json": {i: keep.get(i, []) for i in kc[1]}}, "s6.json", kc[1]), enumerate(jp.chunks(jp.IMGS, 3))):
                res.update(r)
        pick = {}
        for i in jp.IMGS:
            c = keep.get(i, []); k = res.get(i, {}).get("i", 0)
            if c:
                x = c[min(int(k), len(c) - 1)]; pick[i] = {"cap": x["line"], "bridge": x.get("bridge", ""), "why": res.get(i, {}).get("why", "")}
        _save("J3_pick.json", pick)
    print("J3 picks", len(pick), flush=True)
