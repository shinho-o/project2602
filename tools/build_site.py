"""web/review.html → docs/ (GitHub Pages용 단독 페이지)

사용: python tools/build_site.py [Apps Script 웹 앱 URL]
- 아티팩트용 본문에 doctype/head/기본 스타일을 씌우고, 사진을 docs/img/에 복사한다.
"""
import json, os, re, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "web", "review.html"), encoding="utf-8").read()
url = sys.argv[1] if len(sys.argv) > 1 else ""
if url:
    assert re.match(r"^https://script\.google\.com/macros/s/[\w-]+/exec$", url), "웹 앱 URL 형식이 아님"
    src = src.replace('const ENDPOINT="";', f'const ENDPOINT="{url}";', 1)
head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta property="og:title" content="이 제목, 웃겨요?">'
        '<meta property="og:description" content="AI가 쓴 짤 제목 심사. 5분이면 끝나요.">'
        '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>')
# <title>, <meta>, <link>, <style> 는 head로, 나머지는 body로
m = re.search(r"</style>", src)
html = head + src[: m.end()] + "</head><body>" + src[m.end():] + "</body></html>"
docs = os.path.join(ROOT, "docs")
os.makedirs(os.path.join(docs, "img"), exist_ok=True)
open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(html)
items = json.load(open(os.path.join(ROOT, "data", "v3_review_set.json"), encoding="utf-8"))["items"]
for i in sorted({x["img"] for x in items}):
    shutil.copy(os.path.join(ROOT, "web", "img", i + ".jpg"), os.path.join(docs, "img", i + ".jpg"))
open(os.path.join(docs, ".nojekyll"), "w").close()
print("docs/ 생성", "(저장 연결됨)" if url else "(저장 URL 없음: 복사만)")
