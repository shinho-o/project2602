"""웃기는 사람 짜임(조건 J): 분위기 파악 → 렌즈 7개 동시 발상 → 다리 놓기 → 뻔한 것 빼기 → 다듬기 → 고르기.
각 단계는 서로 분리된 claude -p 세션. 사용: python tools/joker_pipeline.py [stage]
산출: data/joker_J/*.json  (원문 커뮤니티 예시 파일은 비공개 폴더에서만 읽음)"""
import json, os, re, sys, shutil, subprocess, random
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SET = os.environ.get("JOKER_SET", "")  # "" = 1차(fr_ 60장), "set2" = 새 사진 40장
OUT = os.path.join(ROOT, "data", "joker_J" + ("_" + SET if SET else "")); os.makedirs(OUT, exist_ok=True)
WORK = os.path.join(os.environ["LOCALAPPDATA"], "Temp", "jokerJ" + SET)
POOL = json.load(open(os.path.join(ROOT, "data/htype_pool.json"), encoding="utf-8"))
IMGS = sorted(POOL) if not SET else json.load(open(os.path.join(ROOT, "data/photo_set2.json"), encoding="utf-8"))["selected40"]
LEX = json.load(open(os.path.join(ROOT, "data/joker_lexicon_current.json"), encoding="utf-8"))
REAL = json.load(open(os.path.join(ROOT, "data/register_corpus/real_pool_100.json"), encoding="utf-8"))
TONE = ("말맛 기준(실제 20대 대화 통계): 짧게(대부분 10자 안팎), 마침표 없음, 설명 없이 반응하듯 툭. "
        "자주 쓰는 끝맺음 ~는데 ~니까 ~겠다 ~던데 ~하네 ~거지 ~거임 ~할듯 ~구나 ~더라 ~아님. 웃음이 터진 말은 ~겠다 ~하네 ~할듯 같은 평가·추측 끝맺음이 많음. "
        "AI 티 금지: ~습니다 ~네요 ~군요, 마침표·느낌표로 끝내기, '결국', '~라는 것', '~것 같다', 설명조. 대학·알바·과제 같은 '20대 공감 소재' 억지로 끌어오지 말 것(아재 같음). "
        "수위: 보통(가벼운 욕·까기 허용). 집단 비하·실존 개인 저격·미성년 성적 내용은 금지.")
LENSES = [
    ("등장인물", "사진 속 누군가가 지금 실제로 할 법한 말 한마디"),
    ("커뮤니티 결", "실제 커뮤니티 웃음 댓글들(real_pool.json)이 상황을 받는 방식(뭘 집어서 어떻게 비트는지)을 흉내"),
    ("어휘·밈", "lexicon.json의 20대 어휘·밈 중 이 장면에 딱 맞는 것 하나가 데려오는 세계(게임·캐릭터·아이돌·스포츠·요즘 밈)에 빗대기. 맞는 게 없으면 쓰지 말 것"),
    ("까기·받아치기", "사진 속 대상이나 상황을 가볍게 깎아내리거나, 누가 했을 법한 말을 받아 비틀기"),
    ("엉뚱한 연상", "사진과 상관없어 보이는 단어 하나에서 출발해 억지로 이어 붙이기"),
    ("무심한 한마디", "1~4단어로 성의 없이 툭 던지는 김빼기"),
    ("태연", "말도 안 되는 상황을 자기 일상·업무처럼 아무렇지 않게 말하기"),
]

def run_session(name, task, files, out_name, photos=None):
    d = os.path.join(WORK, name); shutil.rmtree(d, ignore_errors=True); os.makedirs(d + "/out")
    open(d + "/TASK.md", "w", encoding="utf-8").write(task)
    for fn, obj in files.items():
        json.dump(obj, open(os.path.join(d, fn), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    if photos:
        os.makedirs(d + "/photos")
        for i in photos: shutil.copy(os.path.join(ROOT, "web/img", i + ".jpg"), d + "/photos/")
    r = subprocess.run([shutil.which("claude.cmd") or shutil.which("claude") or "claude", "-p", "TASK.md를 읽고 그대로 수행해라.", "--allowedTools", "Read", "Write", "Glob",
                        "--no-session-persistence", "--model", "claude-opus-5-5"], cwd=d, stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3600)
    p = os.path.join(d, "out", out_name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}

def chunks(xs, n):
    return [xs[i::n] for i in range(n)]

def stage1():
    task = ("# ① 분위기 파악\n사진(photos/)마다 이상한 점 한 줄과, 한국 20대 누구나 바로 할 법한 뻔한 반응 8개를 적는다. 웃기려 하지 말고 흔한 것을. "
            "existing.json의 기존 제목도 이미 나온 것이므로 참고.\n출력 out/s1.json: {\"fr_001\": {\"odd\": \"...\", \"obvious\": [8개]}, ...} 사진 전부")
    res = {}
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda k_c: run_session(f"s1_{k_c[0]}", task, {"existing.json": {i: list(POOL.get(i, {}).values()) for i in k_c[1]}}, "s1.json", k_c[1]), enumerate(chunks(IMGS, 3))):
            res.update(r)
    json.dump(res, open(OUT + "/s1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return res

def stage2(s1):
    res = {i: [] for i in IMGS}
    def one(lens):
        name, desc = lens
        task = (f"# ② 동시 발상: \"{name}\" 렌즈만 가진 발상가\n렌즈: {desc}.\n사진(photos/)마다 생각나는 대로 짧게 5개. 다듬지 말고 다른 렌즈는 신경 쓰지 마라. "
                "s1.json의 뻔한 반응(obvious)과 겹치지 않게.\n" + TONE +
                f"\n출력 out/s2.json: {{\"fr_001\": [\"...\", 5개], ...}} 사진 전부")
        files = {"s1.json": s1}
        if name == "커뮤니티 결": files["real_pool.json"] = REAL
        if name == "어휘·밈": files["lexicon.json"] = LEX
        return name, run_session(f"s2_{name}", task, files, "s2.json", IMGS)
    with ThreadPoolExecutor(7) as ex:
        for name, r in ex.map(one, LENSES):
            for i, ideas in r.items():
                if i in res: res[i] += [{"lens": name, "x": x} for x in ideas]
    json.dump(res, open(OUT + "/s2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return res

def stage3(s1, s2):
    task = ("# ③ 다리 놓기\ns2.json에는 사진마다 서로 다른 렌즈에서 동시에 떠오른 발상들이 있다. 사진(photos/)을 보고, 서로 다른 렌즈의 발상 2~3개를 묶어 "
            "둘(셋)이 만나는 한 점(같은 소리, 같은 모양, 같은 구조, 같은 말투)을 찾고 그 점을 축으로 한 줄로 합쳐라. "
            "다리 종류: 닮음 / 원인 / 순간 감정 / 다음 장면 / 관계 뒤집기 / 격 낙차 / 태연한 정상화 / 소리·말장난 / 까기 / 받아치기 / 과장 / 자기비하 / 맥락 비틀기.\n"
            "사진마다 8개. 무심한 한마디 렌즈의 발상은 다리 없이 그대로 2개까지 포함해도 됨.\n"
            "출력 out/s3.json: {\"fr_001\": [{\"bridge\": \"...\", \"pivot\": \"...\", \"line\": \"...\"}], ...} 사진 전부")
    res = {}
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda k_c: run_session(f"s3_{k_c[0]}", task, {"s2.json": {i: s2[i] for i in k_c[1]}, "s1.json": {i: s1.get(i, {}) for i in k_c[1]}}, "s3.json", k_c[1]), enumerate(chunks(IMGS, 3))):
            res.update(r)
    json.dump(res, open(OUT + "/s3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return res

def bigrams(s):
    s = re.sub(r"[\s.,!?…~'\"ㅋㅎ]", "", str(s)); return {s[i:i+2] for i in range(len(s) - 1)}
def sim(a, b):
    A, B = bigrams(a), bigrams(b)
    return 0 if not A or not B else len(A & B) / min(len(A), len(B))

def stage4(s1, s3):
    keep = {}
    for i, js in s3.items():
        base = s1.get(i, {}).get("obvious", []) + list(POOL.get(i, {}).values())
        keep[i] = [j for j in js if max([sim(j.get("line", ""), o) for o in base] + [0]) < 0.5]
    json.dump(keep, open(OUT + "/s4_keep.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return keep

BLOCK = [r"습니다$", r"세요$", r"네요$", r"군요$", r"\.$", r"!$", r"중이다$", r"것 같다$", r"^결국", r"라는 것"]
def stage5(keep):
    task = ("# ⑤ 다듬기\nkeep.json에 사진마다 후보가 있다. 사진(photos/)을 보고 후보마다 다듬어라: 웃긴 단어·반전을 문장 맨 끝에, 군더더기 빼고 가장 짧게(25자 안팎), "
            "사진 속 인물의 입말(또는 구경꾼의 받아치기). 뜻과 다리는 바꾸지 말 것. 말투 예시는 real_pool.json의 실제 사람 웃음 댓글(그 결만, 베끼지 말 것)과 아래 기준.\n" + TONE +
            "\n출력 out/s5.json: {\"fr_001\": [{\"line\": \"다듬은 문장\", \"bridge\": \"...\"}], ...} 사진 전부")
    res = {}
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda k_c: run_session(f"s5_{k_c[0]}", task, {"keep.json": {i: keep[i] for i in k_c[1]}, "real_pool.json": REAL}, "s5.json", k_c[1]), enumerate(chunks(IMGS, 3))):
            res.update(r)
    for i in res:
        res[i] = [dict(x, line=re.sub(r"[.!]+$", "", x.get("line", "").strip())) for x in res[i]]
        res[i] = [x for x in res[i] if x["line"] and not any(re.search(b, x["line"]) for b in BLOCK)]
    json.dump(res, open(OUT + "/s5.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return res

def stage6(s5):
    task = ("# ⑥ 고르기\ns5.json에 사진마다 다듬은 후보가 있다. 사진(photos/)을 보고 처음 보는 한국 20대가 소리 내 웃을 것 1개를 골라라. "
            "무난한 것보다 한 방이 큰 것, 사진을 보자마자 연결되는 것, AI 같지 않은 입말.\n"
            "출력 out/s6.json: {\"fr_001\": {\"i\": 순번(0부터), \"why\": \"한 줄\"}, ...} 사진 전부")
    res = {}
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda k_c: run_session(f"s6_{k_c[0]}", task, {"s5.json": {i: s5[i] for i in k_c[1]}}, "s6.json", k_c[1]), enumerate(chunks(IMGS, 3))):
            res.update(r)
    pick = {}
    for i in IMGS:
        c = s5.get(i, []); k = res.get(i, {}).get("i", 0)
        if c: pick[i] = {"cap": c[min(int(k), len(c) - 1)]["line"], "bridge": c[min(int(k), len(c) - 1)].get("bridge", ""), "why": res.get(i, {}).get("why", "")}
    json.dump(pick, open(OUT + "/J_pick.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); return pick

def _load(name):
    p = os.path.join(OUT, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None

if __name__ == "__main__":
    # 끊겨도 이어서: 이미 저장된 단계는 건너뜀 (단계 내용은 그대로)
    s1 = _load("s1.json") or stage1(); print("s1", len(s1), flush=True)
    s2 = _load("s2.json") or stage2(s1); print("s2", sum(len(v) for v in s2.values()), flush=True)
    s3 = _load("s3.json") or stage3(s1, s2); print("s3", sum(len(v) for v in s3.values()), flush=True)
    keep = _load("s4_keep.json") or stage4(s1, s3); print("s4 keep", sum(len(v) for v in keep.values()), flush=True)
    s5 = _load("s5.json") or stage5(keep); print("s5", sum(len(v) for v in s5.values()), flush=True)
    pick = _load("J_pick.json") or stage6(s5); print("J picks", len(pick), flush=True)
