---
name: results
description: 구글 시트의 심사 응답을 가져와 로컬에 스냅샷으로 저장하고, 잠근 분석 계획대로 요약한다. "결과 봐 줘", "지금 어때", "응답 몇 개", "/results"일 때 사용.
---

# 결과 보기

1. 시트 읽기 (Google Sheets 커넥터, 시트 ID `176Z4sTUJdwu07lIFH2tfK4eFVn1zXXBj0UmHiww3rA4`):
   - `v3 응답!A1:S` (평가), `댓글!A1:F` (후기), `맞히기!A1:I` (AI 맞히기)
2. 스냅샷 저장: `data/snapshots/responses_<YYYYMMDD_HHMM>.json` 에 원본 그대로 (gitignore 대상, 공개 저장소에 올리지 않음).
3. `data/analysis_plan.md`(수정 1~6 포함)의 제외 규칙 적용:
   - 본인 세션(닉네임 test, 8nikonde 등) 제외
   - 지시형 확인 문항(A905~A908)에서 지시와 다른 답 → 세션 제외
   - 같은 세션·같은 제목은 마지막 답
   - 주 분석은 회차 1만
4. 요약:
   - 사람 수(성별·나이), 경로(`경로` 열), 회차별 응답 수
   - v6 사진의 B/G/K 조건별 웃김 비율과 Wilson 95% 구간, 조건당 평가 수 (목표 200)
   - 사람 명작(A801~) vs AI 제목 참고 비교, 맞히기 정답률
   - 새 제목 제안(S열), 새 후기
5. 표본이 적으면 "경향"이라고만 말한다. 결과를 보고 분석 규칙을 바꾸지 않는다.
6. `process/timeline.md`에 한 줄 기록.
