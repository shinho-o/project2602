"""삼행시 도구: 첫 글자 검사 + 사이트용 제시어 카드 이미지.

사용:
  python tools/samhaengsi.py check <후보.json>     # [{"word":..,"text":"줄1\n줄2\n줄3", ...}] 검사 결과 출력
  python tools/samhaengsi.py card <제시어> [<제시어> ...]   # web/img/sh_<번호>.jpg 생성
"""
import json, sys, os, re, hashlib
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 두음법칙으로 흔히 허용되는 첫소리 (삼행시 관습: '리' 자리에 '이'로 시작해도 봐줌)
DUEUM = {"라": "나", "래": "내", "로": "노", "뢰": "뇌", "루": "누", "르": "느", "랴": "야", "려": "여",
         "례": "예", "료": "요", "류": "유", "리": "이", "녀": "여", "뇨": "요", "뉴": "유", "니": "이", "냐": "야"}
HANGUL = re.compile(r"[가-힣]")


def first_syllable(line):
    m = HANGUL.search(line)
    return m.group(0) if m else ""


def check(word, text):
    """줄 수와 각 줄 첫 글자가 제시어 글자와 맞는지. 반환: (ok, 메모 목록)"""
    syl = [c for c in word if HANGUL.match(c)]
    lines = [l.strip() for l in re.split(r"\n|\s/\s", text.strip()) if l.strip()]
    notes = []
    if len(lines) != len(syl):
        return False, [f"줄 수 {len(lines)} ≠ 글자 수 {len(syl)}"]
    ok = True
    for s, l in zip(syl, lines):
        # 줄 앞의 '라:' '리!' 같은 진행자 표기는 떼고 본다
        body = re.sub(r"^\s*[가-힣]\s*[:!：]\s*", "", l)
        f = first_syllable(body)
        if f == s:
            continue
        if DUEUM.get(s) == f:
            notes.append(f"'{s}'→'{f}' 두음 허용")
            continue
        ok = False
        notes.append(f"'{s}' 자리에 '{f or '없음'}'")
    return ok, notes


def card(word, idx=None):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1080, 720
    im = Image.new("RGB", (W, H), (28, 28, 32))
    d = ImageDraw.Draw(im)
    big = ImageFont.truetype("C:/Windows/Fonts/malgunbd.ttf", 230 if len(word) <= 3 else int(690 / len(word)))
    small = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", 48)
    label = f"{len(word)}행시"
    w = d.textlength(label, font=small)
    d.text(((W - w) / 2, 110), label, font=small, fill=(170, 170, 180))
    w = d.textlength(word, font=big)
    d.text(((W - w) / 2, 220), word, font=big, fill=(255, 255, 255))
    name = idx or "sh_" + hashlib.sha1(word.encode()).hexdigest()[:6]
    out = os.path.join(ROOT, "web", "img", name + ".jpg")
    im.save(out, quality=88)
    return name


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "check":
        rows = json.load(open(sys.argv[2], encoding="utf-8"))
        bad = 0
        for r in rows:
            ok, notes = check(r["word"], r["text"])
            bad += not ok
            if not ok or notes:
                print(("통과" if ok else "탈락"), r["word"], "|", r["text"].replace("\n", " / "), "|", "; ".join(notes))
        print(f"{len(rows)}개 중 탈락 {bad}개")
    elif cmd == "card":
        for w in sys.argv[2:]:
            print(w, "->", card(w))
