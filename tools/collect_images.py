"""Openverse에서 퍼블릭 도메인(CC0, PDM) 사진을 받아 images/pool/에 저장한다.

사용: python tools/collect_images.py [검색어당 개수] [검색어 ...]
결과: images/pool/<id>.jpg, images/pool/meta.csv (출처, 라이선스, 원본 링크)
"""
import csv
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POOL = os.path.join(ROOT, "images", "pool")
META = os.path.join(POOL, "meta.csv")
UA = {"User-Agent": "caption-test-client/0.1"}

QUERIES = [
    "funny animal", "grumpy cat", "surprised dog", "sleeping animal", "goat",
    "seal", "pigeon", "duck", "frog", "owl", "squirrel", "hamster",
    "pareidolia", "face in object", "awkward",
]
FIELDS = ["id", "query", "title", "license", "creator", "source", "url", "landing", "width", "height", "file"]


def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    per_query = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    queries = sys.argv[2:] or QUERIES
    os.makedirs(POOL, exist_ok=True)
    seen = set()
    if os.path.exists(META):
        with open(META, encoding="utf-8") as f:
            seen = {row["id"] for row in csv.DictReader(f)}
    new_file = not os.path.exists(META)
    with open(META, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            w.writeheader()
        for q in queries:
            params = urllib.parse.urlencode({"q": q, "license": "cc0,pdm", "page_size": 20, "mature": "false"})
            try:
                data = get_json(f"https://api.openverse.org/v1/images/?{params}")
            except Exception as e:
                print(f"[skip] {q}: {e}")
                continue
            got = 0
            for r in data.get("results", []):
                if got >= per_query:
                    break
                if r["id"] in seen or (r.get("width") or 0) < 600:
                    continue
                name = r["id"][:8] + ".jpg"
                try:
                    req = urllib.request.Request(r["url"], headers=UA)
                    with urllib.request.urlopen(req, timeout=30) as resp:
                        body = resp.read()
                    if len(body) < 20000:
                        continue
                    with open(os.path.join(POOL, name), "wb") as out:
                        out.write(body)
                except Exception as e:
                    print(f"[fail] {r['url']}: {e}")
                    continue
                seen.add(r["id"])
                got += 1
                w.writerow({
                    "id": r["id"], "query": q, "title": (r.get("title") or "")[:80],
                    "license": r.get("license"), "creator": r.get("creator"), "source": r.get("source"),
                    "url": r["url"], "landing": r.get("foreign_landing_url"),
                    "width": r.get("width"), "height": r.get("height"), "file": name,
                })
            print(f"{q}: {got}")
            time.sleep(1)


if __name__ == "__main__":
    main()
