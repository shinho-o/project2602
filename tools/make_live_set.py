"""v7 라이브 세트: all_review_set에서 밋밋한 무료 사진 제목을 빼고 v7(레전드 44장: N/B/H)을 더한다.
사용: python tools/make_live_set.py  → data/live_set_v7.json (사이트가 이 파일을 씀)"""
import json, os, re, csv, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
base = J("data/all_review_set.json")
def keep(it):
    i, im = it["id"], it["img"]
    if re.match(r"^(B7|G7|K7|A8|A9)", i): return True
    if re.match(r"^F(5\d\d|60\d|610)$", i): return True
    return False
items = [x for x in base["items"] if keep(x)]
N = J("data/v7N_captions.json"); B = J("data/v7B_captions.json")
lk = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "images/legend_kr/sources.csv"), encoding="utf-8-sig"))}
idmap = dict(base.get("id_map", {}))
new = []
for k, x in enumerate(N): new.append({"id": f"N{701+k}", "img": x["img"], "cap": x["cap"]}); idmap[f"N{701+k}"] = "v7 N (후보 10개 + 고르기, 군중 피드백)"
for k, x in enumerate(B): new.append({"id": f"B{801+k}", "img": x["img"], "cap": x["cap"]}); idmap[f"B{801+k}"] = "v7 B (기본 지시, Opus 5.5)"
h = 856
for img in sorted({x["img"] for x in N}):
    r = lk[img]
    if r["my_take"] == "노잼" or not r["caption"].strip() or h > 899: continue
    new.append({"id": f"A{h}", "img": img, "cap": r["caption"].strip()}); idmap[f"A{h}"] = "v7 H (원래 커뮤 레전드 제목)"; h += 1
# v7b: 새로 모은 사진 82장 (images/legend_kr2)
if os.path.exists(os.path.join(ROOT, "data/v7bN_captions.json")):
    N2 = J("data/v7bN_captions.json"); B2 = J("data/v7bB_captions.json")
    lk2 = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "images/legend_kr2/sources.csv"), encoding="utf-8-sig"))}
    for k, x in enumerate(N2): new.append({"id": f"N{789+k}", "img": x["img"], "cap": x["cap"]}); idmap[f"N{789+k}"] = "v7b N (후보 10개 + 고르기, 군중 피드백)"
    for k, x in enumerate(B2): new.append({"id": f"B{845+k}", "img": x["img"], "cap": x["cap"]}); idmap[f"B{845+k}"] = "v7b B (기본 지시, Opus 5.5)"
    h2 = 101
    for img in sorted({x["img"] for x in N2}):
        c = lk2[img]["caption"].strip()
        if not c or img in ("lk2_085",): continue
        new.append({"id": f"H{h2}", "img": img, "cap": c}); idmap[f"H{h2}"] = "v7b H (원래 커뮤 제목)"; h2 += 1
# 측정기 점검용 음성 대조: 사진을 그냥 설명한 문장 (분석 계획 수정 10)
if os.path.exists(os.path.join(ROOT, "data/controls_v10.json")):
    for x in J("data/controls_v10.json"):
        new.append({"id": x["id"], "img": x["img"], "cap": x["cap"]}); idmap[x["id"]] = "대조 Z (사진 설명만, 노잼 기준선)"
# 야간 루프 제안 X (2026-11-29, 대사형, 분석 계획 수정 12, 탐색)
if os.path.exists(os.path.join(ROOT, "data/loop/20261129/captions.json")):
    for k, x in enumerate(J("data/loop/20261129/captions.json")):
        new.append({"id": f"X{101+k}", "img": x["img"], "cap": x["cap"]}); idmap[f"X{101+k}"] = "루프 X1 (대사형 한마디, 20261129 제안)"
# 새 사진 60장 (코미디 야생동물 공모전 본선작, 2026-11-30, 수정 14, 탐색): P = 기본, Q = 스킬+지식, R = 추상화 원리 (S는 노잼 판정으로 미배포)
for pre, f, lab in [("P", "data/fresh_B_captions.json", "fresh P (기본 지시, 새 사진)"), ("Q", "data/fresh_SK_captions.json", "fresh Q (압축 스킬 + 공통 지식 은행, 공감 소재 금지)"), ("R", "data/fresh_A_captions.json", "fresh R (추상화 원리 6개 + 지식 은행, 예시 없음)")]:
    if os.path.exists(os.path.join(ROOT, f)):
        for k, x in enumerate(J(f)):
            new.append({"id": f"{pre}{101+k}", "img": x["img"], "cap": x["cap"]}); idmap[f"{pre}{101+k}"] = lab
for x in new:
    dst = os.path.join(ROOT, "web", "img", x["img"] + ".jpg")
    if not os.path.exists(dst): shutil.copy(os.path.join(ROOT, "images", "fresh" if x["img"].startswith("fr_") else "legend_kr2" if x["img"].startswith("lk2_") else "legend_kr", "clean", x["img"] + ".jpg"), dst)
out = {"_note": "v7 라이브 세트 (수정 7). 무료 사진 옛 제목 제외 + v7 레전드 44장", "items": items + new, "id_map": idmap,
       "human_meta": base.get("human_meta"), "legend_meta": base.get("legend_meta")}
json.dump(out, open(os.path.join(ROOT, "data/live_set_v7.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("kept", len(items), "new", len(new), "photos", len({x["img"] for x in out["items"]}))
