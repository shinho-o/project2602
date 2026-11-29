# 관련 연구 (HCI 포지셔닝, 2026-11-28)

조사 에이전트 보고서 정리. [V] = 초록이나 공식 페이지 확인, [P] = 프리프린트이거나 학회 정보 일부만 확인. 저자 목록 일부는 확인이 덜 됐으니 인용 전에 DOI 페이지에서 다시 확인.

## 꼭 인용할 것

| 논문 | 핵심 | 이 프로젝트와의 관계 |
|---|---|---|
| [V] Park et al. (2026) K-Humor, Findings of EMNLP 2026 https://aclanthology.org/2026.findings-emnlp.1936/ | 한국 문화 기반 농담 생성. 다중 에이전트(문화 인식, 청중 시뮬레이션, 편집)가 단일 프롬프트보다 나음. 그래도 사람 농담이 창의성에서 앞섬 | **가장 가까운 한국어 선행연구.** 저쪽은 규칙·에이전트 방식, 이쪽은 취향 보유자 + 군중 데이터 방식. 앞서 "한국어 유머 데이터셋 없음"이라고 했던 부분은 이 논문 기준으로 고쳐야 함 |
| [V] Shankar et al. (2024) Who Validates the Validators? UIST '24 https://arxiv.org/abs/2404.12272 | 사람은 출력물을 채점하면서 기준을 만들어 간다 (criteria drift) | "규칙을 미리 정해 둘 수 없다"는 관찰을 HCI 용어로 설명 |
| [V] Dong et al. (2024) Can LLM be a Personalized Judge? Findings of EMNLP 2024 https://aclanthology.org/2024.findings-emnlp.592 | 페르소나 LLM 판정자의 개인 선호 일치율 약 70%, 확신 높은 표본에서 80% 이상 | v2 통과 예측 실험의 기준선 |
| [V] Chakrabarty et al. (2025) Can AI writing be salvaged? CHI '25 https://arxiv.org/abs/2409.14509 | 작가 편집으로 LLM 글 특유 습관 7범주 분류, LAMP 코퍼스 | 본인 "AI 티" 코멘트를 이 7범주와 비교 |
| [V] Sakabe et al. (2026) Oogiri, AAAI-26 https://arxiv.org/abs/2511.09133 | LLM은 중하위권. LLM은 참신성, 사람은 공감을 중시 | 공유 지식이 웃음을 만든다는 관찰 지지 |
| [V] Mirowski et al. (2024) A Robot Walks into a Bar, FAccT '24 https://arxiv.org/abs/2405.20956 | 코미디언 20명. LLM 개그는 고정관념적이고 밋밋, 안전 정렬로 수위 검열. 커뮤니티 기반 정렬 제안 | "AI스러운 무난함" 문제의 선행 보고, 커뮤니티 정렬과 연결 |
| [V] Zhang et al. (2024) NeurIPS D&B https://arxiv.org/abs/2406.10522 | New Yorker 캡션 220만, 투표 2.5억. 밴딧으로 투표 수집 | 투표 설계의 직계 선행연구 |

## 그 밖에

- [V] Wu, Weber, Müller (2025) IUI '25: 평균은 AI 단독이 높지만 최상위 밈은 사람 것 https://arxiv.org/abs/2501.11433
- [V] Ge et al. (2025) Jokeasy: 실시간 소재 공급이 아이디어를 풍부하게 함 https://arxiv.org/abs/2602.09496
- [V] Gorenz & Schwarz (2024) PLOS ONE: 일반인 평가에서는 ChatGPT 농담이 사람과 비슷하거나 높음 https://doi.org/10.1371/journal.pone.0305364
- [V] Chakrabarty et al. (2024) Art or Artifice? CHI '24: LLM 판정과 전문가 판정이 양의 상관 없음 https://arxiv.org/abs/2309.14556
- [V] Ramos et al. (2020) Interactive machine teaching, HCI 저널: 사람이 교사로 기계를 가르치는 틀 https://doi.org/10.1080/07370024.2020.1734931
- [P] Zou & Xu (2026): 전문가 사고과정 주석 약 100개로 창작 품질 판단 이전 (동료심사 전) https://arxiv.org/abs/2605.25977
- [V] Hessel et al. (2023) ACL Best Paper https://aclanthology.org/2023.acl-long.41
- [V] Gordon et al. (2021) Disagreement Deconvolution, CHI '21: 주석자 불일치를 반영하면 성능 과대평가가 드러남 https://doi.org/10.1145/3411764.3445423
- [V] Gordon et al. (2022) Jury Learning, CHI '22: 주석자 개별 모델링 https://arxiv.org/abs/2202.02950
- [V] Kirk et al. (2024) PRISM, NeurIPS D&B: 누구의 선호로 정렬하느냐가 결과를 바꿈 https://arxiv.org/abs/2404.16019
- [V] Zhong et al. (2024) CVPR: 다국어 오오기리 데이터셋 Oogiri-GO https://arxiv.org/abs/2312.02439
- [P] Murakami et al. (2025) Oogiri-Master https://arxiv.org/abs/2512.21494
- [V] Nguyen et al. (2025) MemeQA, ACL 2025 (pp. 18926–18946): 밈 이해를 7개 인지 측면으로 평가 https://aclanthology.org/2025.acl-long.927
- [P] Shaib et al. (2025) Measuring AI Slop: slop은 AI 생성 여부와 별개 구성개념 https://arxiv.org/abs/2509.19163
- [V] Jakesch et al. (2023) PNAS: 사람의 AI 글 판별 휴리스틱은 틀리기 쉬움 https://doi.org/10.1073/pnas.2208839120
- [V] Russell et al. (2025) ACL: LLM을 자주 쓰는 사람은 AI 글을 잘 탐지 https://aclanthology.org/2025.acl-long.267

## 후보 연구 질문

- RQ1. 유머 캡션에서 "AI스러움"과 "재미"는 독립된 지각 차원인가? 규칙으로 AI스러움을 줄이면 재미는 어떻게 변하는가?
- RQ2. 취향 보유자 1인의 수락/거절과 "왜" 코멘트는 LLM의 판단 예측 정확도를 얼마나 높이는가? (규칙 / 예시 은행 / 코멘트 포함 비교)
- RQ3. 공유 지식의 니치함 수준은 군중의 선택과 "다 노잼" 비율을 어떻게 예측하는가?

## 학회 (마감일은 직접 확인 필요)

- CHI 2027 Posters: 주최 측 페이지에 2027-01-21(AoE)로 나옴 https://chi2027.acm.org/authors/posters/
- IUI 2027 Posters & Demos, C&C, CSCW/UIST Posters, DIS LBW, ACL/EMNLP 유머·비유 언어 워크숍, HCI Korea

## 출판하려면 필요한 것

1. IRB (취향 보유자 코멘트와 군중 투표 모두 인간 대상 연구)
2. 같은 사진 세트에서 조건 비교: 기본 LLM / 규칙 / 예시 은행 / 예시 은행+코멘트 / 사람 캡션. 평가자에게 조건 숨김
3. 지표: 4지선다 승률, Bradley-Terry 점수, AI스러움 별도 평정, 두 축의 상관, 취향 예측 정확도(Cohen's κ, AUC)
4. 규모 (포스터 기준 대략): 사진 30~50장, 캡션 수백 개, 평가자 100~200명, 캡션당 20~30표
5. 취향 보유자 1인의 한계: 2~3명으로 늘려 상호 일치도를 보거나, 1인칭 연구로 명시
6. 거절 코멘트 주제 분석, Chakrabarty et al. 7범주와 비교
7. 프롬프트, 모델 버전, 데이터 공개
