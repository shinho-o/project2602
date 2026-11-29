# 짤 제목 심사 프로젝트

한국 20대가 웃는 제목학원식 짤 제목을 AI가 쓰게 만들고, 블라인드 사람 투표로 검증하는 수업 프로젝트 (마감 2026-12-10). 핵심 질문: 하네스(규칙 + 감 있는 1인의 판정 예시 + 트렌드 + 공통 지식)가 AI 제목을 더 웃기게 만드는가. 사람 명작은 목표선(참고)일 뿐 주 비교가 아니다.

## 구조
- 심사 페이지 원본 `web/review_v5.html` → `tools/build_site.py` → `docs/` (site 브랜치, GitHub Pages: https://shinho-o.github.io/project2602/)
- 응답 저장: Google Apps Script `tools/apps_script.gs` → 시트 "짤 제목 심사 데이터" (`v3 응답`, `댓글`, `맞히기` 탭). 스크립트를 바꾸면 본인이 Apps Script에서 새 버전으로 재배포해야 한다
- 제목 세트 `data/all_review_set.json` (id_map: 조건 표시). 제목 생성은 대화와 분리된 `claude -p` 세션으로 (`data/*_task.md`)
- 하네스 `harness/rules.md`, 조사 `research/`, 보고서 `reports/`

## 지켜야 할 것
- 예측·가설·분석 계획은 결과 보기 전에 sha256으로 잠근다 (`data/*.lock`). 응답이 들어온 뒤 설계를 바꾸면 `data/analysis_plan.md`에 "수정 N"을 붙이고 다시 잠근다
- 잠금(`.lock`)을 만들거나 고치면 바로 main 브랜치(작업 폴더 `C:/p2602_main`)에 복사해 커밋·push한다. GitHub 시각이 사전 잠금의 증거다
- 날짜는 시스템 날짜를 쓴다 (11/30을 미리 적은 실수가 있었음). 연구 노트 `notebook/`은 저장소에 올리지 않는다
- AI 판정을 정답으로 쓰지 않는다. 정답은 사람 투표뿐
- 본인(연구자) 판정은 군중 분석에서 제외
- 화면 문구는 -니다체. 음슴체(~함/~됨), ~누 체, 이모지 금지 (`tools/precheck.py`가 push 전에 검사)
- 사진: 실존 인물 얼굴·종교 이미지 제외, 인터넷 사진은 출처를 `images/*/sources.csv`에 기록
- `.env`(유튜브 API 키)와 응답 스냅샷은 커밋하지 않는다
- 작업마다 `process/timeline.md`(+필요시 decisions.md, insights.md)에 기록. 본인의 가설·통찰 발언은 `notebook/연구노트_본인.md`에 원문으로
- 사용자에게는 한국어로 답한다

## 자주 쓰는 명령
- 배포: `/deploy` 스킬 (빌드 → 검사 → push → 실제 사이트 확인)
- 결과: `/results` 스킬 (시트 스냅샷 → 분석 계획대로 요약)
