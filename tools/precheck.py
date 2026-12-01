"""배포 전 자동 검사 (Claude Code PreToolUse 훅에서 호출).

stdin으로 훅 JSON을 받아, Bash 명령에 "git push"가 있을 때만 검사한다.
1. docs/index.html 의 <script> 문법 (node --check)
2. 심사 페이지 화면 문구에 음슴체(~됨/~함/~없음 등)가 있는지 (제목 데이터 ITEMS 줄은 제외)
3. 화면 문구에 "~누" 체가 있는지
실패하면 push를 막고 이유를 알려 준다. 직접 실행: python tools/precheck.py --run
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOW = {"괜찮음", "웃김", "다음", "처음", "닉네임", "마음", "이름", "게임", "느낌", "그림"}


def check():
    errs = []
    for page in ["docs/index.html", "docs/type/index.html"]:
        fp = os.path.join(ROOT, page)
        if not os.path.exists(fp):
            continue
        html = open(fp, encoding="utf-8").read()
        m = re.search(r"<script>(.*)</script>", html, re.S)
        if not m:
            errs.append(page + " 에 <script>가 없습니다"); continue
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(m.group(1))
        r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
        os.unlink(f.name)
        if r.returncode != 0:
            errs.append(page + " JS 문법 오류: " + (r.stderr.strip().splitlines() or ["?"])[-1])
        elif page == "docs/type/index.html":  # smoke: 가짜 DOM으로 첫 화면을 실제로 그려 본다
            js = r"const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');const js=s.match(/<script>([\s\S]*)<\/script>/)[1];let h='';const el={set innerHTML(v){h=v},get innerHTML(){return h},querySelectorAll:()=>[]};global.location={search:'?from=test',origin:'',pathname:''};global.document={getElementById:i=>i==='app'?el:{value:''}};new Function(js)();if(!h.includes('문항'))throw new Error('첫 화면이 비어 있음')"
            r = subprocess.run(["node", "-e", js, fp], capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode != 0:
                errs.append(page + " 실행 오류: " + next((l for l in r.stderr.splitlines() if "Error" in l), "?"))
    src = "\n".join(open(os.path.join(ROOT, "web", f), encoding="utf-8").read() for f in ["review_v5.html", "type_test.html"] if os.path.exists(os.path.join(ROOT, "web", f)))
    lines = [l for l in src.splitlines() if not l.lstrip().startswith(("const ITEMS=", "const POOL="))]
    text = "\n".join(lines)
    # 화면에 보이는 글: 태그 사이 텍스트, placeholder, 따옴표 안 한글 문자열
    chunks = re.findall(r">([^<>]*[가-힣][^<>]*)<", text) + re.findall(r'placeholder="([^"]*)"', text) + re.findall(r'"([^"]*[가-힣][^"]*)"', text)
    bad = set()
    for c in chunks:
        for w in re.findall(r"([가-힣]+)(?=[\s.,!?)\"']|$)", c):
            if w in ALLOW or len(w) < 2:
                continue
            if re.search(r"(됨|함|없음|있음|같음|했음|봄|임)$", w):
                bad.add(w)
            if re.search(r"[가-힣]누$", w) and w not in ("하누",) and not w.endswith("버튼누"):
                if re.search(r"(하누|했누|되누|뭐하누|없누|있누)$", w):
                    bad.add(w)
    if bad:
        errs.append("화면 문구에 음슴체/~누 체: " + ", ".join(sorted(bad)[:12]))
    return errs


def main():
    if "--run" in sys.argv:
        e = check()
        print("\n".join(e) if e else "검사 통과")
        sys.exit(1 if e else 0)
    try:
        d = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    cmd = (d.get("tool_input") or {}).get("command", "")
    if "git push" not in cmd:
        sys.exit(0)
    e = check()
    if e:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": "배포 전 검사 실패: " + " / ".join(e)}}, ensure_ascii=False))
    sys.exit(0)


if __name__ == "__main__":
    main()
