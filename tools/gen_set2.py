"""새 사진 40장(photo_set2)에 P·K·J·J2·J3 생성. P = fresh_B_task(기본 지시), K = joker_K_task, J 계열 = joker_pipeline/J2/J3 (JOKER_SET=set2).
산출 data/joker_J_set2/{P,K,J,J2,J3}_pick.json. 끊겨도 다시 실행하면 저장된 것은 건너뜀."""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
os.environ["JOKER_SET"] = "set2"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import joker_pipeline as jp
OUT = jp.OUT; IMGS = jp.IMGS; ROOT = jp.ROOT
def have(n): return os.path.exists(os.path.join(OUT, n))

def gen_P():
    if have("P_pick.json"): return
    t = open(os.path.join(ROOT, "data/fresh_B_task.md"), encoding="utf-8").read()
    t = re.sub(r"사진: .*\n", "사진: " + " ".join(IMGS) + "\n", t, count=1)
    r = jp.run_session("set2_P", t, {}, "captions.json", IMGS)
    json.dump({x["img"]: x["cap"] for x in r} if isinstance(r, list) else r, open(os.path.join(OUT, "P_pick.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def gen_K():
    if have("K_pick.json"): return
    t = open(os.path.join(ROOT, "data/joker_K_task.md"), encoding="utf-8").read()
    K = {}
    def one(kc):
        k, mine = kc
        return jp.run_session(f"set2_K{k}", t, {"lexicon.json": jp.LEX, "real_pool.json": jp.REAL, "existing.json": {}}, "k.json", mine)
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(one, enumerate(jp.chunks(IMGS, 2))): K.update(r)
    json.dump(K, open(os.path.join(OUT, "K_pick.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def run(script):
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", script)], env=dict(os.environ, JOKER_SET="set2", PYTHONIOENCODING="utf-8"), check=False)

if __name__ == "__main__":
    with ThreadPoolExecutor(3) as ex:
        fP = ex.submit(gen_P); fK = ex.submit(gen_K); fJ = ex.submit(run, "joker_pipeline.py")
        fP.result(); print("P done", flush=True); fK.result(); print("K done", flush=True); fJ.result(); print("J done", flush=True)
    run("joker_J2.py"); print("J2 done", flush=True)
    run("joker_J3.py"); print("J3 done", flush=True)
    for n in ["P", "K", "J", "J2", "J3"]:
        p = os.path.join(OUT, n + "_pick.json"); print(n, len(json.load(open(p, encoding="utf-8"))) if os.path.exists(p) else "MISSING")
