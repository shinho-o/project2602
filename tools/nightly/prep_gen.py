"""분리 세션 폴더 준비: python prep_gen.py D"""
import json, os, shutil, sys
D = sys.argv[1]
tmp = os.path.join(os.environ["TEMP"], f"nightly_{D}")
os.makedirs(os.path.join(tmp, "photos"), exist_ok=True)
os.makedirs(os.path.join(tmp, "out"), exist_ok=True)
pick = json.load(open(f"C:/project2602/data/loop/{D}/_pick.json"))
for p in pick:
    shutil.copy(f"C:/project2602/web/img/{p}.jpg", os.path.join(tmp, "photos", f"{p}.jpg"))
shutil.copy(f"C:/project2602/data/loop/{D}/TASK.md", os.path.join(tmp, "TASK.md"))
shutil.copy("C:/project2602/harness/rules.md", os.path.join(tmp, "rules.md"))
json.dump({"photos": pick, "rule": "v7·v7b 사진 중 X(20261129) 20장 제외, 연구자 제외 평가 수 적은 순, 동률은 시드 D 무작위"},
          open(f"C:/project2602/data/loop/{D}/photos.json", "w", encoding="utf-8"), ensure_ascii=False)
os.remove(f"C:/project2602/data/loop/{D}/_pick.json")
print(tmp, sorted(os.listdir(tmp)), len(os.listdir(os.path.join(tmp, "photos"))))
