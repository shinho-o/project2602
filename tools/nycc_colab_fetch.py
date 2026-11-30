"""코랩에서 뉴요커 데이터 받기 (로컬 raw/big/dl.sh와 같은 출처). 사용: NYCC_DIR=/content/nycc/ python tools/nycc_colab_fetch.py"""
import os, json, urllib.request
from concurrent.futures import ThreadPoolExecutor
D = os.environ["NYCC_DIR"]; RAW = D + "raw/big/"; os.makedirs(RAW, exist_ok=True)
H = "https://huggingface.co/datasets/yguooo/newyorker_caption_ranking/resolve/main/"


def get(url, path):
    if not (os.path.exists(path) and os.path.getsize(path) > 0):
        for _ in range(3):
            try:
                urllib.request.urlretrieve(url, path); return
            except Exception:
                pass


cs = set()
for s in ["train", "validation", "test"]:
    get(H + f"gpt4o_description/{s}.jsonl", RAW + f"desc_{s}.jsonl")
    cs |= {json.loads(l)["contest_number"] for l in open(RAW + f"desc_{s}.jsonl", encoding="utf-8")}
with ThreadPoolExecutor(16) as ex:
    list(ex.map(lambda c: get(H + f"ranking/source/{c}.csv", RAW + f"{c}.csv"), sorted(cs)))
print("대회", len(cs), "csv", sum(f.endswith(".csv") for f in os.listdir(RAW)))
