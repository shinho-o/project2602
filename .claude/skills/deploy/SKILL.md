---
name: deploy
description: 심사 페이지를 빌드하고 GitHub Pages(site 브랜치)에 배포한 뒤 실제 사이트에 반영됐는지 확인한다. "배포", "사이트에 올려", "/deploy"일 때 사용.
---

# 배포

1. 빌드: `python tools/build_site.py "https://script.google.com/macros/s/AKfycbzVZ2PZ23g8kMoac_-pKFv4NHVcr7Sis5Ocm_CGMt-gJj0XwYyenn7QOxa3VM24mPW1/exec"`
2. 검사: `PYTHONIOENCODING=utf-8 python tools/precheck.py --run` (JS 문법, 음슴체·~누 체). 실패하면 고치고 다시. push 때 훅이 한 번 더 막는다.
3. 커밋: `git add docs web/review_v5.html tools/` 후 한 줄 메시지 + 저장소 규칙의 Co-Authored-By. 브랜치는 `site`.
4. push: `GIT_TERMINAL_PROMPT=0 git push -q origin site` (멈추면 run_in_background로 다시)
5. 반영 확인: 바뀐 문자열 하나를 골라 `curl -s https://shinho-o.github.io/project2602/ | grep -q '<문자열>'`를 5초 간격으로 최대 2분.
6. `process/timeline.md`에 한 줄 기록하고, 응답 중인 실험 설계가 바뀌었으면 `data/analysis_plan.md`에 수정 항목을 붙이고 `sha256sum data/analysis_plan.md >> data/analysis_plan.lock`.
7. 사용자에게: 무엇이 바뀌었는지, 실제 사이트 확인 결과, 직접 폰으로 한 판 해 볼 것을 짧게.

주의: 응답을 받는 중이라 배포는 묶어서 하루 1~2번. 화면 문구는 -니다체.
