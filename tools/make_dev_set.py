"""연구자 개발용 세트 (docs/dev/). 군중 페이지와 분리. 새 사진 60장에 P/Q/R(배포 중) + 제거 실험 조건 T/M/W.
사용: python tools/make_dev_set.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
live = json.load(open(os.path.join(ROOT, "data/live_set_v7.json"), encoding="utf-8"))["items"]
# ID 앞에 d를 붙여 군중 페이지 집계(적게 평가된 것 먼저)와 섞이지 않게 한다. dP101 = 배포 중인 P101과 같은 제목
items = [{"id": "d" + x["id"], "img": x["img"], "cap": x["cap"]} for x in live if x["img"].startswith("fr_") and x["id"][0] in "PQR"]
for pre, f in [("T", "abl_T_captions.json"), ("M", "abl_M_captions.json"), ("W", "abl_W_captions.json")]:
    p = os.path.join(ROOT, "data", f)
    if not os.path.exists(p):
        continue
    rows = sorted(json.load(open(p, encoding="utf-8")), key=lambda o: o["img"])
    items += [{"id": f"d{pre}{101 + i}", "img": o["img"], "cap": o["cap"].strip()} for i, o in enumerate(rows)]
json.dump({"_note": "연구자 개발용 (닉네임 test). 군중 분석과 무관", "items": items},
          open(os.path.join(ROOT, "data/dev_set.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(len(items), Counter(x["id"][0] for x in items))
