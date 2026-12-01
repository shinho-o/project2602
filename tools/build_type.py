"""유머 유형 테스트 빌드: web/type_test.html + data/htype_pool.json + htype_labels.json -> docs/type/index.html
사용: python tools/build_type.py <exec URL> [--preview 폴더] [--set1 = 예전 fr_ 60장]  (preview는 사진을 같은 폴더 img/에 둠, 저장 안 함)"""
import json, os, re, sys, shutil, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "web/type_test.html"), encoding="utf-8").read()
SET2 = "--set1" not in sys.argv  # 수정 21부터 기본은 새 사진 40장 × P·K·J·J2·J3
if SET2:
    pool = {}
    for c in ["P", "K", "J", "J2", "J3"]:
        for img, v in json.load(open(os.path.join(ROOT, f"data/joker_J_set2/{c}_pick.json"), encoding="utf-8")).items():
            pool.setdefault(img, {})[c] = v["cap"] if isinstance(v, dict) else v
    pool = {k: v for k, v in pool.items() if len(v) == 5}
else:
    pool = json.load(open(os.path.join(ROOT, "data/htype_pool.json"), encoding="utf-8"))
lab = {}
lp = os.path.join(ROOT, "data/htype_labels_set2.json" if SET2 else "data/htype_labels.json")
if os.path.exists(lp):  # {img: {cond: type}}
    lab = json.load(open(lp, encoding="utf-8"))
items = [{"img": img, "caps": [{"c": c, "cap": cap, "t": int(lab.get(img, {}).get(c, 0))} for c, cap in v.items()]} for img, v in sorted(pool.items())]
src = src.replace("const POOL=[];", "const POOL=" + json.dumps(items, ensure_ascii=False).replace("<", "\\u003c") + ";", 1)
bp = os.path.join(ROOT, "data/htype_bonus.json")  # [{img,t,cap}] V 조건의 고르지 않은 후보
bonus = json.load(open(bp, encoding="utf-8")) if os.path.exists(bp) else []
src = src.replace("const BONUS=[];", "const BONUS=" + json.dumps(bonus, ensure_ascii=False).replace("<", "\\u003c") + ";", 1)
if "--preview" in sys.argv:
    out = sys.argv[sys.argv.index("--preview") + 1]; os.makedirs(out + "/img", exist_ok=True)
    src = src.replace('const IMG="../img/";', 'const IMG="img/";', 1)
    for x in items: shutil.copy(os.path.join(ROOT, "web/img", x["img"] + ".jpg"), out + "/img/")
else:
    out = os.path.join(ROOT, "docs/type"); os.makedirs(out, exist_ok=True)
    src = src.replace('const ENDPOINT="";', f'const ENDPOINT="{sys.argv[1]}";', 1)
os.makedirs(out + "/types", exist_ok=True)
for p in glob.glob(os.path.join(ROOT, "promo/types/type*.png")): shutil.copy(p, out + "/types/")
open(out + "/index.html", "w", encoding="utf-8").write(src)
print("wrote", out + "/index.html", len(items), "items")
