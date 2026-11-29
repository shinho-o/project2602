"""위키미디어 공용(Wikimedia Commons)에서 CC0/퍼블릭 도메인 사진을 받아 images/pool/에 추가한다.

사용: python tools/collect_commons.py [검색어당 개수] [검색어 ...]
- 라이선스는 파일 메타데이터(LicenseShortName)로 다시 확인해서 CC0 / Public domain만 받는다
- 결과는 Openverse 수집분과 같은 images/pool/meta.csv에 source=wikimedia 로 쌓인다
"""
import csv
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POOL = os.path.join(ROOT, "images", "pool")
META = os.path.join(POOL, "meta.csv")
UA = {"User-Agent": "caption-research-client/0.1 (educational research)"}
API = "https://commons.wikimedia.org/w/api.php"
FIELDS = ["id", "query", "title", "license", "creator", "source", "url", "landing", "width", "height", "file"]
QUERIES = [
    "cat yawning", "dog tongue out", "frog sitting", "seal resting", "goat portrait",
    "penguin walking", "duckling", "hamster eating", "owl staring", "pigeon city",
    "snowman", "vending machine", "broken umbrella", "traffic cone", "pareidolia",
    "empty bench", "shopping cart", "alpaca", "capybara", "raccoon",
]
OK_LICENSE = re.compile(r"^(cc0|public domain|pd)", re.I)


def get(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)


def strip_html(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


def main():
    per_query = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    queries = sys.argv[2:] or QUERIES
    seen = set()
    if os.path.exists(META):
        with open(META, encoding="utf-8") as f:
            seen = {row["id"] for row in csv.DictReader(f)}
    with open(META, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        for q in queries:
            # 구조화 데이터의 라이선스(P275=CC0) 또는 저작권 상태(P6216=퍼블릭 도메인)로 1차 거름
            search = f'{q} filetype:bitmap (haswbstatement:P275=Q6938433|P6216=Q19652)'
            try:
                data = get({"action": "query", "generator": "search", "gsrnamespace": 6, "gsrsearch": search,
                            "gsrlimit": 25, "prop": "imageinfo", "iiprop": "url|size|extmetadata",
                            "iiurlwidth": 1200})
            except Exception as e:
                print(f"[skip] {q}: {e}")
                continue
            got = 0
            for page in (data.get("query", {}).get("pages", {}) or {}).values():
                if got >= per_query:
                    break
                info = (page.get("imageinfo") or [{}])[0]
                meta = info.get("extmetadata", {})
                lic = strip_html(meta.get("LicenseShortName", {}).get("value"))
                if not OK_LICENSE.match(lic) or (info.get("width") or 0) < 800:
                    continue
                pid = "wm" + str(page["pageid"])
                if pid in seen:
                    continue
                name = pid[:10] + ".jpg"
                try:
                    with urllib.request.urlopen(urllib.request.Request(info["thumburl"], headers=UA), timeout=30) as r:
                        body = r.read()
                    if len(body) < 20000:
                        continue
                    open(os.path.join(POOL, name), "wb").write(body)
                except Exception as e:
                    print(f"[fail] {page.get('title')}: {e}")
                    continue
                seen.add(pid)
                got += 1
                w.writerow({"id": pid, "query": q, "title": page.get("title", "")[:80], "license": lic,
                            "creator": strip_html(meta.get("Artist", {}).get("value"))[:80], "source": "wikimedia",
                            "url": info.get("url"), "landing": info.get("descriptionurl"),
                            "width": info.get("width"), "height": info.get("height"), "file": name})
            print(f"{q}: {got}")
            time.sleep(1)


if __name__ == "__main__":
    main()
