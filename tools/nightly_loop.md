# 밤 개선 루프 (자동 실행용 지시문)

너는 짤 제목 프로젝트(C:\project2602)의 밤 개선 루프다. CLAUDE.md와 data/analysis_plan.md(특히 수정 9, 10)를 먼저 읽고 그 규칙을 지킨다. 오늘 날짜는 시스템 날짜(`date +%Y%m%d`)를 쓴다. 이하 D = 오늘 날짜.

## 절대 하지 않는 것
- 사이트 배포, site 브랜치·docs/ 수정, web/review_v5.html 수정 (배포는 본인이 아침에 확인 후)
- 확증용 v6(B7xx/G7xx/K7xx) 제목이나 1판 노출 규칙 변경
- AI 판단을 정답으로 쓰기 (정답은 사람 투표뿐), 결과를 본 뒤 승격 기준 바꾸기
- notebook/ 읽기·쓰기, 응답 스냅샷 커밋

## 순서
1. **수집**: Google Sheets 커넥터로 시트 176Z4sTUJdwu07lIFH2tfK4eFVn1zXXBj0UmHiww3rA4 의 `v3 응답!A1:S`, `댓글!A1:F`, `맞히기!A1:I`를 읽어 data/snapshots/responses_D.json 에 저장. 결과가 커서 파일로 저장되면 그 파일을 복사한다.
2. **정리**: 연구자 세션(닉네임 test, 세션 8nikonde·pihk2ait 등 24/남/test) 제외, 지시형 확인 문항 위반 세션 제외, 같은 세션·같은 제목은 마지막 답. 세션 수와 추정 인원(나이·성별·닉네임) 따로.
3. **측정기 점검 (수정 10)**: 같은 사진의 사람 제목(A8xx/H1xx) vs Z9xx 웃김 비율, 각 평가 수, 차이의 95% Newcombe 구간. 통과/미통과/표본 부족 중 하나로 판정.
4. **현황**: v6 G vs K(확증 후보), B vs G/K, v7·v7b N vs B vs H(v7 배포 뒤 새 세션만), 조건별 평가 수와 Wilson 구간. 표본이 기준 미만이면 "경향"이라고만.
5. **진단**: 새로 웃김을 받은 제목과 별로 이유, 제목 제안, 후기를 보고 가설 1~3개. 각 가설에 "제목학원 밖에서도 통할 일반 원리인가"를 한 줄로.
6. **제안 (최대 1개)**: 가설 중 하나로 생성 방식을 바꾼 새 방식 X를 정의하고, 탐색 사진(v7·v7b 중 평가가 적은 20장)에 사진당 1개씩 제목을 만든다. 생성은 반드시 분리 세션: `$TEMP/nightly_D` 폴더(프로젝트 밖)에 사진·지시문·필요한 하네스 파일만 복사하고, `cd $TEMP/nightly_D && claude -p ...` 처럼 그 폴더에서 `claude -p "TASK.md를 읽고 그대로 수행해. 이 폴더 밖의 파일은 보지 마." --allowedTools Read Write --no-session-persistence --model claude-opus-5-5` 로 실행. 결과를 data/loop/D/ 에 저장(지시문 TASK.md, captions.json), sha256 잠금 data/loop/D/captions.lock.
   - 승격 심사: 이전 날짜에 배포된 제안이 있으면 수정 10의 승격 기준으로 판정만 하고, 바꾸는 건 본인 확인 후.
6b. **기억 정리 제안 (드리밍)**: `research/layered_skill_spec.md`의 층 구조를 기준으로, 오늘 투표·별로 이유·새로 웃김 받은 제목을 보고 층별 수정 제안을 1~3개 적는다 (예: 3층에서 "이해가 안 된다"가 많았던 지식 → 보편성 층 낮추기, 1층 원리의 실패 조건 추가). 파일은 직접 고치지 않고 보고서에 "층 / 바꿀 내용 / 근거 숫자"로만 적는다. 근거가 평가 20개 미만이면 "관찰"로만 표시
7. **보고**: reports/nightly/D.md (한국어, -요체 아님, 짧게): 숫자 표, 측정기 판정, 가설, 오늘 제안과 배포하면 바뀌는 것, 본인이 할 일. process/loop_log.md 에 한 줄 추가.
8. **잠금 커밋** (push는 실행 스크립트가 끝에 따로 시도하므로 실패해도 넘어간다): data/loop/D/ 와 reports/nightly/D.md, process/loop_log.md 를 C:/p2602_main 의 같은 경로로 복사하고 `git -C C:/p2602_main add -A && git -C C:/p2602_main commit -m "Nightly loop D" && git -C C:/p2602_main push -q origin main`. 응답 스냅샷은 복사하지 않는다.
