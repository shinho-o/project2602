"""web/review.html → docs/ (GitHub Pages용 단독 페이지)

사용: python tools/build_site.py <Apps Script 웹 앱 URL>
- v3+v4 통합 세트 하나를 docs/ 에 만든다 (링크 하나). 옛 /v4/ 주소는 docs/ 로 넘긴다.
"""
import json, os, re, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUNDS = [("all", "data/live_set_v7.json", "docs", 15), ("dev", "data/dev_set.json", "docs/dev", 15)]  # 사진당 1제목이라 실제로는 사진 수(32)만큼  # 마지막 값: 사람당 보여 줄 개수 (0=전부)
url = sys.argv[1] if len(sys.argv) > 1 else ""
if url:
    assert re.match(r"^https://script\.google\.com/macros/s/[\w-]+/exec$", url), "웹 앱 URL 형식이 아님"
base = open(os.path.join(ROOT, "web", "review_v5.html"), encoding="utf-8").read()  # v5 틀: 나이·성별, 사진당 1제목, 주의 확인, 본 적 있음
head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8">'
        '<script data-goatcounter="https://humor-harness.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
        '<meta name="robots" content="noindex,nofollow">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta property="og:title" content="이 짤 제목, 웃긴가요?">'
        '<meta property="og:image" content="https://shinho-o.github.io/project2602/og.jpg">'
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        '<meta name="twitter:card" content="summary_large_image">'
        '<meta property="og:description" content="사진마다 붙은 제목이 웃긴지 골라 주세요. 15장, 2분 정도 걸립니다.">'
        '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>')
for rnd, setfile, outdir, maxn in ROUNDS:
    items = json.load(open(os.path.join(ROOT, setfile), encoding="utf-8"))["items"]
    src = base.replace('const ROUND="v3";', f'const ROUND="{rnd}";', 1).replace("const MAXN=0;", f"const MAXN={maxn};", 1)
    src = re.sub(r"const ITEMS=\[.*?\];", lambda m: "const ITEMS=" + json.dumps(
        [{"id": x["id"], "img": x["img"], "cap": x["cap"]} for x in items], ensure_ascii=False).replace("<", "\u003c") + ";", src, count=1, flags=re.S)
    if url:
        src = src.replace('const ENDPOINT="";', f'const ENDPOINT="{url}";', 1)
    m = re.search(r"</style>", src)
    html = head + src[: m.end()] + "</head><body>" + src[m.end():] + "</body></html>"
    out = os.path.join(ROOT, outdir)
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(html)
    for i in sorted({x["img"] for x in items}):
        shutil.copy(os.path.join(ROOT, "web", "img", i + ".jpg"), os.path.join(out, "img", i + ".jpg"))
    print(rnd, len(items), "->", outdir)
shutil.rmtree(os.path.join(ROOT, "docs", "v4"), ignore_errors=True)
os.makedirs(os.path.join(ROOT, "docs", "v4"))
open(os.path.join(ROOT, "docs", "v4", "index.html"), "w", encoding="utf-8").write(
    '<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=../"><a href="../">이동</a>')
shutil.copy(os.path.join(ROOT, "web", "og.jpg"), os.path.join(ROOT, "docs", "og.jpg"))
open(os.path.join(ROOT, "docs", ".nojekyll"), "w").close()
print("저장 연결됨" if url else "저장 URL 없음: 복사만")
