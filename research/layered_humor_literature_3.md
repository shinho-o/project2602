# 문헌 확인 3: 비교 평가, 유머 취향 개인차, 원리별 생성

작성일: 2026-12-01. 웹 검색 후 초록이나 본문을 직접 열어 본 것만 적었습니다.
표시 규칙: [본문] 본문(HTML)을 열어 확인, [초록] 초록 페이지만 확인, [미확인] 검색 결과 요약으로만 보았고 원문을 열지 못함.
이미 다른 문서에서 다룬 Zhang et al. 2024(NYCC best-of-N), LiteraryTaste, HumorDB, Jentzsch & Kersting은 반복하지 않습니다.

---

## 주제 1. 쌍 비교(pairwise) vs 단독 절대 평가

### 확인한 문헌
1. **Narimanzadeh, Badie-Modiri, Smirnova, Chen (2023).** Crowdsourcing subjective annotations using pairwise comparisons reduces bias and error compared to the majority-vote method. *Proc. ACM HCI (CSCW2)*. https://arxiv.org/abs/2305.20042 [초록]
   - 주관적 구성 개념을 크라우드로 라벨링할 때 "쌍 비교 + Elo 점수"가 다수결 라벨보다 무작위 오차와 편향 증폭을 모두 줄인다고 보고합니다. 근거는 에이전트 기반 시뮬레이션과 실제 데이터입니다.
   - 필요한 무작위 비교 수가 항목 수 N에 대해 대략 O(N log N)으로 늘어난다고 합니다.
   - 주의: 유머 데이터가 아니고, 결과의 상당 부분이 시뮬레이션입니다.
2. **Kinnear, Jones, Davies (2025).** Comparative judgement as a research tool: A meta-analysis of application and reliability. *Behavior Research Methods* 57, 222. https://pmc.ncbi.nlm.nih.gov/articles/PMC12246014 [본문]
   - 비교 판단(CJ) 세션 101개(논문 41편, 76%가 교육 연구)를 메타분석했습니다. 척도 분리 신뢰도(SSR) 중앙값 .91, 반분 신뢰도(SHR) 중앙값 .79입니다.
   - 적응형 짝짓기는 SSR을 부풀립니다(적응형 평균 .92, 비적응형 .85).
   - 권고: SSR 기준을 .7이 아니라 .8로 하고, 대상 1개당 비교를 약 10회 이상(논문의 NCR 지표로 20 이상) 확보합니다. 새로운 용도라면 그 두 배를 권합니다.
   - 같은 검색에서 "Pollitt(2012)의 'CJ가 루브릭보다 신뢰도가 높다'는 주장은 SSR 과대추정 때문에 낙관적일 수 있다"는 반론도 보였습니다(Frontiers in Education 2021, "On the Bias and Stability of the Results of Comparative Judgment"). [미확인]
3. **Wolfert, Girard, Kucherenko, Belpaeme (2021).** To Rate or Not To Rate: Investigating Evaluation Methods for Generated Co-Speech Gestures. *ICMI '21*. https://arxiv.org/abs/2108.05709 [초록]
   - 생성물 평가에서 쌍 비교가 평정보다 평가자 간 신뢰도가 높았고, 약간 더 빨랐습니다. 두 방식의 순위는 유의하게 상관했습니다. 소규모 연구에는 쌍 비교를 권합니다.
   - 피로를 줄인다는 말은 저자의 추론이고 측정값이 아닙니다(검색 요약 기준).
4. **Checco & Demartini (2016).** Pairwise, Magnitude, or Stars: What's the Best Way for Crowds to Rate? arXiv:1609.00683. https://arxiv.org/abs/1609.00683 [초록]
   - 크라우드 평점 39,000개로 별점, 쌍 비교, 크기 추정을 비교했습니다. 초록에는 "각각 장단점(노력, 예측 정확도, 필요 평가 수)이 있다"는 말만 있고 승자가 적혀 있지 않습니다. 본문 수치는 확인하지 못했습니다.
5. **Ajayi & Mitra (2026, 투고 중).** HumorRank: A Tournament-Based Leaderboard for Evaluating Humor Generation in LLMs. https://www.alphaxiv.org/abs/2604.19786 [초록]
   - "7점인지 8점인지는 말하기 어려워도 둘 중 뭐가 더 웃긴지는 쉽게 고른다"는 논리로 쌍 비교 + Bradley-Terry를 씁니다. 그러나 판정자는 LLM이고, 쌍 비교와 절대 평가의 신뢰도를 직접 비교한 결과는 없습니다. 근거가 아니라 설계 선택입니다.
6. **SemEval-2026 Task 1 시스템 논문 "lmfaoooo"** https://arxiv.org/pdf/2606.00022 [미확인] — 유머 선호 학습에서 쌍 학습이 절대 점수보다 강한 신호였다는 내용이 검색 요약에 보였으나 열어 보지 못했습니다.

### 대비(contrast) 효과
- 두 제목을 나란히 놓았을 때 각 제목의 웃김 자체가 달라지는지를 직접 측정한 연구는 찾지 못했습니다.
- 가장 가까운 것은 Manstead 등(1983)의 공포/코미디 영상 순서 효과입니다(공포 뒤 코미디가 더 웃기게 평가). https://orca.cardiff.ac.uk/id/eprint/44728/ [미확인, 검색 요약만]
- 2023년 *HUMOR* 저널 이탈리아 농담 연구: 이해 과제를 먼저 하면 웃김 점수가 낮아졌다는 과제 이월 효과. https://www.degruyterbrill.com/document/doi/10.1515/humor-2023-0020/pdf [미확인]

### 정리
- 쌍 비교가 주관적 판단에서 평가자 간 일치를 높인다는 근거는 여러 분야에 있지만, 유머에서 사람끼리 두 방식을 직접 비교한 연구는 찾지 못했습니다.
- "쌍 비교가 더 재미있다/덜 지친다"는 참여자 경험 근거는 얇습니다. 대부분 추론이고 측정값이 드뭅니다. 연구자가 느낀 재미는 문헌으로 뒷받침되지 않은 관찰로 적어야 합니다.

### 이 프로젝트에 주는 시사점
- (b) 유형 테스트의 선택 데이터는 Bradley-Terry로 묶어 조건 비교에 쓸 수 있습니다. 다만 (a) 절대 평가와 섞지 말고 별도 분석으로 두고, 사전 잠금된 분석 계획에 "수정 N"으로 추가해야 합니다.
- 재미가 더하다는 관찰을 주장으로 쓰려면 한 번 쓰는 데 걸린 시간, 중도 이탈률, 완료 후 "재미있었습니까" 1문항 같은 측정을 같이 받아야 합니다.
- 나란히 놓으면 대비 효과가 생길 수 있으므로 좌우 위치와 짝을 무작위로 바꾸고, "둘 다 별로" 비율도 따로 보고합니다.

---

## 주제 2. 유머 취향의 개인차

### 확인한 문헌
1. **Ruch, W. (1992).** Assessment of appreciation of humor: Studies with the 3WD humor test. In Spielberger & Butcher (Eds.), *Advances in Personality Assessment* Vol. 9, 27-75. 국제유머학회 검사 목록: https://humorstudies.org/ISHS%20Test%20Bank/TestCat_3WD.htm [본문, 원 책은 미확인]
   - 감상(appreciation) 검사입니다. 농담과 만화 35개(A/B형, 앞 5개는 워밍업), 축약형 K는 50개. 각 항목을 "웃김"과 "불쾌함" 두 축으로 0-6점 평정합니다.
   - 구조 기반 2요인(불일치-해소, 넌센스) + 내용 기반 1요인(성적 유머).
   - 신뢰도: 내적 일관성 .67-.93(대부분 .80 이상), 평행형 .67-.93(중앙값 .86), 재검사 .54-.85(중앙값 .73).
2. **Martin et al. (2003).** Individual differences in uses of humor... Development of the Humor Styles Questionnaire. *J. Research in Personality* 37, 48-75. [미확인, 서지만 확인]
   - 4개 스타일(친화, 자기고양, 공격, 자기비하), 각 8문항. 유머를 "어떻게 쓰는가"를 묻는 자기보고이지 "무엇이 웃긴가"를 재는 감상 검사가 아닙니다.
3. **Ruch & Heintz (2017).** Experimentally Manipulating Items Informs on the (Limited) Construct and Criterion Validity of the Humor Styles Questionnaire. *Frontiers in Psychology* 8, 616. https://pmc.ncbi.nlm.nih.gov/articles/PMC5397520/ [본문]
   - 문항에서 유머 부분을 빼도 점수가 상당 부분 유지되어, 4개 중 3개 척도(자기고양, 공격, 자기비하)는 분산의 주된 원천이 유머가 아니라고 결론냅니다. 친화 척도만 비교적 지지됩니다.
   - 유머 외 맥락을 통제하면 HSQ와 주관적 안녕감의 관계가 사라졌습니다.
4. **Murakami, Kamigaito, Takamura, Okumura (2026).** Who Laughs with Whom? Disentangling Influential Factors in Humor Preferences across User Clusters and LLMs. arXiv:2601.03103. https://arxiv.org/html/2601.03103v1 [본문]
   - 일본 오오기리 데이터: 제시어 908개, 답 14,389개, 투표 57,751개, 사용자 276명(투표 100개 이상만).
   - 투표 이력(TF-IDF, SVD 100차원)을 K-means로 7개 군집. 실루엣 점수 0.025로 군집 경계가 매우 흐립니다.
   - 군집마다 BTL 모형으로 언어 특징 45개 + 유머 전략 라벨 11개(GPT-5.1이 붙임, 사람 검수 85.5% 정답)의 영향을 추정. 군집별 선호가 다르고(예: C1은 자기언급 선호, C6은 초현실 넌센스 선호), 말장난과 중간 길이는 대부분 군집에서 양(+)입니다. 군집 간 상관 -0.39에서 0.41.
   - LLM 3종(Gemini 3 Pro, GPT-5.1, Claude Sonnet 4.5)의 선택은 전체 사용자 집계와 약한 음의 상관(-0.22~-0.36), 특정 군집(C0)과는 중간 상관(0.52~0.57).
   - 나이/성별 페르소나 프롬프트로 특정 군집과의 일치가 바뀌었고(예: Gemini female_45가 C0와 0.39에서 0.63), 효과는 모델마다 다릅니다.
   - 한계: 일본어 텍스트만, 인구통계 검증 불가, 활동량 적은 사용자에 일반화 불확실.

### 정리
- 유머 감상의 개인차는 실제로 있고 측정 가능합니다. 3WD 같은 검사는 항목 30-50개로 재검사 신뢰도 중앙값 .73 수준입니다.
- 대규모 투표 데이터에서도 취향 군집은 보이지만 경계가 흐립니다(실루엣 0.025). "당신은 X형"처럼 딱 떨어지는 유형보다 연속적인 성향 점수에 가깝습니다.
- HSQ는 유머 사용 방식 검사이고 타당도 논란이 있으므로 "웃음 취향 유형"의 근거로 쓰기 어렵습니다.

### 이 프로젝트에 주는 시사점
- 지금의 유형 테스트(사진 20장, 원리별 선택 집계)는 오락용으로 표기해야 합니다. 타당한 검사가 되려면 최소한 유형당 문항 수 확보, 같은 사람 재검사 일치도, 결과가 다른 판단(예: (a) 절대 평가 패턴)을 예측하는지 확인이 필요합니다.
- 결과 화면에 "유형"보다 원리별 선택 비율(막대)을 보여 주는 편이 문헌과 맞습니다.
- 응답이 충분히 모이면 Who Laughs with Whom 방식(투표 이력 군집 + 군집별 BTL)으로 사람들이 실제로 원리별로 갈리는지 사후 탐색할 수 있습니다. 이건 사전 잠금 대상이 아닌 탐색 분석으로 표시합니다.

---

## 주제 3. 원리(전략)별로 따로 생성하기 vs 목록 주고 고르게 하기

### 확인한 문헌
1. **Kim & Chilton (2025).** AI Humor Generation: Cognitive, Social and Creative Skills for Effective Humor (HumorSkills). arXiv:2502.07981. https://arxiv.org/html/2502.07981v1 [본문]
   - 단계: 이미지 상세 묘사 → 웃길 만한 시각 요소 찾기 → Z세대 경험 서사/갈등 만들기 → 이미지 중심 15개 + 서사 중심 15개 = 30개 생성(미세조정 GPT-3.5) → Z세대 유머로 미세조정한 GPT-4o 판정기가 상위 5개 선정.
   - 즉 "두 갈래 전략을 따로 생성"하긴 하지만, 원리마다 따로 생성하는 구조는 아닙니다. 절제(ablation) 실험이 없어서 어느 단계가 효과인지 모릅니다. 다양성 지표도 없습니다.
   - 결과(1-5점, 평가자 32명, 관측 6,015개): HumorSkills 평균 2.27, GPT-4o 기본 대비 0.213 높음(p<0.0001), 인스타 상위 댓글이 0.08 더 높음(p=0.053, 동등성 증거는 아님).
2. **Zhang et al. (2025).** Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity. arXiv:2510.01171 (ICLR 2026). https://arxiv.org/html/2510.01171v2 [본문 일부]
   - 모드 붕괴의 한 원인을 선호 데이터의 "전형성 편향"(사람이 익숙한 글을 고름)으로 봅니다. HelpSteer에서 편향 가중치 α≈0.57-0.65 추정.
   - 방법: "답 5개와 각 확률을 말하라"는 분포 수준 프롬프트. 창작(시, 이야기, 농담)에서 직접 프롬프트 대비 다양성 1.6-2.1배.
   - 사람 다양성 평가(4점, Direct / Sequence / VS): 농담 1.83 / 2.93 / 3.01. 농담에서는 "k개를 한 번에 나열"(Sequence)만으로도 대부분의 이득이 나옵니다.
   - 품질: VS-Standard와 Sequence는 품질이 약간 떨어질 수 있고, VS-CoT는 품질을 유지합니다. 원리/페르소나 조건부 생성은 비교 대상에 없었습니다(읽은 범위 기준).
3. **Jiang et al. (2025).** Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond). arXiv:2510.22954, NeurIPS 2025 D&B oral. https://arxiv.org/abs/2510.22954 [초록]
   - 열린 질문 26K개(Infinity-Chat)에서 한 모델 안의 반복과 모델 간 동질화가 뚜렷합니다. 사람 주석 31,250개(예시당 25명).
   - 사람들 취향이 갈리는 출력일수록 LLM 판정기와 보상모델이 사람 평점과 잘 안 맞습니다.
   - 반론: Schaeffer 외 "How Strong Is the Evidence for the Artificial Hivemind?" arXiv:2609.33936 — 기준선이 약하다고 비판. [미확인] 다국어 후속 연구(NeurIPS 2026, 23개 모델 13개 언어)도 검색에만 보였습니다. [미확인]
4. **Wan & Kalman (2025).** Using Generative AI Personas Increases Collective Diversity in Human Ideation. arXiv:2504.13868. https://arxiv.org/html/2504.13868v1 [본문]
   - 페르소나 10개가 각각 플롯 30개 생성. 같은 페르소나 안 유사도 평균 0.92, 페르소나 간 0.20. 즉 조건을 나눠 주면 조건 사이는 크게 벌어지지만 한 조건 안에서는 거의 같은 것을 반복합니다.
   - 평이한 프롬프트와의 직접 비교와 품질 측정은 없습니다.
5. **Dubey (2025).** HumorPlanSearch. arXiv:2508.11429. https://arxiv.org/html/2508.11429v1 [본문] — 전략 12개를 생성해 쓰지만 전략 다양성 자체의 효과를 검증한 절제 실험은 없고, 본문에 사람 평가 수치가 없습니다. 근거로 쓰기 약합니다.
6. 페르소나 프롬프트와 어휘 다양성(arXiv:2505.17390): 페르소나가 다양성을 올리지만, 세부 페르소나의 이득은 길이 제한 지정과 비슷한 수준이라는 요약을 봤습니다. [미확인]

### 정리
- "원리 목록을 주고 고르게 하면 한 원리로 쏠린다"는 우리 관찰(47%가 표정 순간 묘사)은 전형성 편향, Hivemind 보고와 방향이 같습니다.
- "원리마다 강제로 따로 생성하면 다양성과 품질이 오른다"를 사람 평가로 직접 검증한 유머 연구는 찾지 못했습니다. 다양성 쪽은 간접 근거(페르소나 간 유사도 0.20, VS와 Sequence의 다양성 향상)가 있지만 품질 쪽은 비어 있습니다.
- 다양성을 올리면 평균 품질이 내려갈 수 있다는 신호(VS-Standard, Sequence)가 있으므로, 다양성과 웃김을 따로 재야 합니다.

### 이 프로젝트에 주는 시사점
- 원리별 강제 생성은 다양성 확보 수단으로는 근거가 있지만, 웃김 향상은 우리 투표로 검증해야 할 열린 질문입니다. 하려면 "목록 주고 자유 선택" 대 "원리별 강제" 조건을 같은 사진에 붙여 예측을 먼저 잠급니다.
- 원리별로 1개씩만 받으면 원리 안에서 또 같은 패턴이 반복될 수 있으므로(페르소나 내 유사도 0.92), 원리당 여러 개를 받고 고르는 단계가 필요합니다. 고르는 단계에 AI 판정을 정답처럼 쓰지 않습니다.
- 원리 라벨은 지금 AI가 붙이고 있으므로, 일부를 사람(본인 외)이 검수해 라벨 정확도를 보고합니다(Who Laughs with Whom도 85.5% 검수치를 보고).

---

## 찾지 못한 것 (빈칸)
- 유머에서 사람 평가자가 쌍 비교와 절대 평가를 직접 비교한 신뢰도 연구
- 나란히 제시가 개별 농담의 웃김을 바꾸는지(대비 효과) 직접 측정한 연구
- 쌍 비교가 참여자 재미/지속 의향을 높인다는 측정 결과
- 원리별 강제 생성 대 자유 선택을 사람 웃김 평가로 비교한 연구
