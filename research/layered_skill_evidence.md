# 층위형 스킬(L0~L4) 근거 조사 (2026-11-30)

연구자 직관: "웃긴 예시를 분석해 넣는 것만으로는 LLM이 웃기게 되지 않는다. 깊은 층은 많은 정보에서 증류한 추상, 중간 층은 몇 개의 구체 지시와 공통 배경지식, 얕은 층은 최신 트렌드·유행어 같은 단기 기억이어야 한다."

표기: **[원문 확인]** 논문 페이지(초록/본문)를 직접 열어 확인했습니다. **[메타데이터만]** Crossref 등으로 서지 정보만 확인했고 내용은 2차 자료입니다. **[2차 확인]** 원문을 열지 못하고 다른 논문의 인용으로만 확인했습니다. 이미 저장소에 있는 Verbalized Sampling(2510.01171), CLoT(CVPR 2024), Artificial Hivemind(2510.22954), Jentzsch & Kersting(WASSA 2023), Gorenz & Schwarz는 다시 조사하지 않고 인용만 합니다.

---

## 1. 선호 학습 모델이 무난한 유머로 쏠리는 이유, 예시를 늘려도 안 풀리는 이유

**1-1. Kirk et al. (2024) Understanding the Effects of RLHF on LLM Generalisation and Diversity.** ICLR 2024. [원문 확인] https://arxiv.org/abs/2310.06452 , https://proceedings.iclr.cc/paper_files/paper/2024/hash/5a68d05006d5b05dd9463dd9c0219db0-Abstract-Conference.html
- RLHF는 SFT보다 분포 밖 일반화는 낫지만 "여러 척도에서 출력 다양성을 크게 줄인다"고 보고합니다. 일반화와 다양성 사이의 맞바꿈으로 정리합니다.
- 설계와의 관계: 기본 프롬프트에서 제목이 "공감형 생활 상황"으로 몰린 현상의 모델 쪽 원인으로 쓸 수 있습니다. 단, 요약·지시 따르기 과제 결과라 유머에 직접 적용한 것은 아닙니다.

**1-2. Padmakumar & He (2024) Does Writing with Language Models Reduce Content Diversity?** ICLR 2024. [원문 확인] https://arxiv.org/abs/2309.05196
- 사람이 InstructGPT와 함께 쓴 글만 다양성이 줄었고(어휘·내용 모두), 기본 GPT-3와 함께 쓴 글은 줄지 않았습니다. 줄어든 원인은 모델이 보탠 텍스트였습니다.
- 설계와의 관계: "피드백 학습 자체가 동질화를 만든다"는 근거입니다. 예시를 더 넣는 것으로는 이 편향이 사라지지 않는다는 주장의 간접 근거가 됩니다.

**1-3. Doshi & Hauser (2024) Generative AI enhances individual creativity but reduces the collective diversity of novel content.** Science Advances 10, eadn5290. [원문 확인: arXiv판] https://arxiv.org/abs/2312.00506 (Science Advances 페이지는 403으로 열리지 않아 검색 결과로 권·호를 확인했습니다)
- GPT-4 아이디어를 받은 작가의 이야기는 개별로는 더 창의적·재밌다고 평가됐지만, 이야기끼리 서로 더 비슷해졌습니다.
- 설계와의 관계: 개별 제목 점수가 올라도 세트 전체는 비슷해질 수 있습니다. 투표 분석에서 평균 점수와 함께 세트 다양성을 따로 봐야 한다는 근거입니다.

**1-4. Min et al. (2022) Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?** EMNLP 2022. [원문 확인] https://arxiv.org/abs/2202.12837
- 분류·선다형 과제에서 예시의 정답 라벨을 무작위로 바꿔도 성능이 거의 안 떨어졌습니다. 예시가 주는 것은 주로 라벨 공간, 입력 분포, **형식**이었습니다.
- 설계와의 관계: "예시를 보여주면 모델이 내용(웃긴 이유)보다 표면 형식(어미, 길이)을 가져간다"는 우리 관찰과 같은 방향입니다. L4를 생성 단계에 넣지 않는 결정을 뒷받침합니다. 단, 분류 과제 결과이고 생성·유머는 아닙니다.

**1-5. Ali, Wolf, Titov (2024) Mitigating Copy Bias in In-Context Learning through Neuron Pruning.** arXiv 2410.01288 (검색 결과상 EACL 2026 Findings로 나오지만 게재 페이지는 열지 않았습니다). [원문 확인: 초록] https://arxiv.org/abs/2410.01288
- LLM이 예시에서 규칙을 배우는 대신 예시의 답을 그대로 베끼는 "복사 편향"이 있고, 이를 담당하는 뉴런을 지우면 ICL 성능이 오릅니다.
- 설계와의 관계: 예시 복사가 모델의 일반적 성향이라는 근거입니다. 합성 과제 중심이라 유머 근거로는 약합니다.

**1-6. Deng, Brucks, Toubia (2026) A Cognitive Framework for Idea Diversity in Large Language Models.** arXiv 2602.20408. [원문 확인: 초록] https://arxiv.org/abs/2602.20408
- LLM은 지식을 하나의 분포로 합쳐 버려 사람 집단처럼 서로 다른 지식 영역을 차지하지 못하고, 한 세션 안에서 먼저 나온 아이디어가 뒤 아이디어를 묶습니다(고착). 평범한 개인 페르소나는 지식 분할을 돕지만 고착을 키우고, CoT는 고착을 줄입니다.
- 설계와의 관계: L2 지식 틀(기제별로 다른 지식 영역을 강제로 꺼내기)이 "지식 합침" 문제를 푸는 방법과 같은 논리입니다. 한 번에 여러 제목을 쓰게 하면 앞 제목에 고착될 수 있다는 경고이기도 합니다.

참고: Terwiesch et al. (2026, arXiv 2607.27553)에 대해 검색 요약이 "few-shot에서 참신성이 더 떨어졌다"고 했지만, 초록에는 그 내용이 없고 본문은 열리지 않았습니다. **[미확인, 인용하지 말 것]**

---

## 2. 에이전트의 층위형 기억, 경험을 추상 규칙으로 증류하기

**2-1. Sumers, Yao, Narasimhan, Griffiths (2024) Cognitive Architectures for Language Agents (CoALA).** TMLR (arXiv v3가 TMLR 카메라 레디). [원문 확인] https://arxiv.org/html/2309.02427v3
- 작업 기억(현재 결정 주기의 활성 정보), 일화 기억(이전 경험), 의미 기억(세계와 자신에 대한 지식), 절차 기억(가중치 속 암묵 지식 + 코드로 쓴 명시 지식)을 나눕니다. 에이전트가 원경험을 추론해 얻은 결론을 의미 기억에 쓰는 것을 "학습"으로 봅니다(Reflexion 예).
- 설계와의 관계: L0~L1(골격·기제)은 절차 기억, L2(지식 틀)는 의미 기억, L3(트렌드)는 자주 갱신되는 의미 기억 또는 작업 기억, L4(사람 판정)는 일화 기억에 대응합니다. 층 이름을 이 틀로 설명하면 보고서에서 설득력이 생깁니다. CoALA는 개념 틀이지 실험 결과는 아닙니다.

**2-2. Zhao et al. (2024) ExpeL: LLM Agents Are Experiential Learners.** AAAI-24. [원문 확인] https://arxiv.org/html/2308.10144
- 학습 과제 경험에서 자연어 "통찰"을 뽑고, 추론 때 통찰과 성공 궤적(원예시)을 함께 불러옵니다. 성공률(ReAct 기준선 대비): HotpotQA 통찰만 36%, 궤적만 31%, 둘 다 39%(기준 28%). ALFWorld 통찰만 50%, 궤적만 55%, 둘 다 59%(기준 40%).
- 저자 해석: 일반 지침이 필요한 과제(HotpotQA)는 통찰이, 구체 행동 순서가 중요한 과제(ALFWorld)는 원예시가 더 도움이 됐고, 둘은 보완적입니다. HotpotQA 통찰을 FEVER로 옮기면 70%(예시 없이 65%, ReAct 63%).
- 설계와의 관계: **부분 지지 + 부분 반박.** 추상이 원예시보다 항상 낫지는 않습니다. 다만 "새 과제로 옮겨 가는 것"은 통찰이 해냈습니다. 제목 쓰기는 정해진 행동 순서보다 일반 판단에 가까워 HotpotQA 쪽이라고 볼 수 있지만, 이것은 우리 해석입니다.

**2-3. Wang, Mao, Fried, Neubig (2024) Agent Workflow Memory.** arXiv 2409.07429 (게재처 표기 없음). [원문 확인] https://arxiv.org/html/2409.07429
- 경험에서 재사용 가능한 루틴(워크플로)을 귀납해 에이전트에게 줍니다. Mind2Web 상대 +24.6%, WebArena 상대 +51.1%. 원예시를 검색해 넣는 Synapse보다 요소 정확도 +5.0, 단계 성공률 +4.0(gpt-3.5).
- 다만 규칙 기반(구체) 대 LM 기반(추상) 귀납 비교에서 Mind2Web 단계 성공률 43.4 대 45.1, WebArena 35.6% 대 35.5%로 차이가 작습니다.
- 설계와의 관계: 추상 루틴이 원예시보다 나은 쪽이지만 **추상화 정도 자체의 효과는 작다**는 점은 정직하게 적어야 합니다.

**2-4. Suzgun et al. (2026) Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory.** EACL 2026, pp. 7080–7106. [원문 확인] https://arxiv.org/html/2504.07952v1 , https://aclanthology.org/2026.eacl-long.333
- 원대화 전체를 덧붙이는 방식(FH)과, 짧고 재사용 가능한 전략만 골라 적는 방식(DC)을 비교했습니다. Claude 3.5 Sonnet AIME 2024: 기준 23.3, FH 26.7, DC 50.0. GPT-4o는 FH가 기준보다 떨어졌습니다(20.0→13.3). 작은 모델(GPT-4o-mini)은 DC로도 거의 나아지지 않았습니다.
- 설계와의 관계: "원경험을 그대로 쌓으면 오히려 방해, 정제한 추상은 도움"이라는 가장 깔끔한 근거입니다. 단, 수학·추론 과제이고 유머는 아닙니다.

**2-5. Park et al. (2023) Generative Agents: Interactive Simulacra of Human Behavior.** UIST 2023. [원문 확인] https://arxiv.org/html/2304.03442v2
- 기억을 상위 "성찰"로 합성하는 구성 요소를 뺀 제거 실험에서 TrueSkill이 전체 29.89 → 성찰 없음 26.88로 떨어졌습니다.
- 설계와의 관계: 원기억 위에 추상 층을 두는 것이 효과가 있다는 근거입니다. 평가 기준이 "그럴듯함"이라 웃김과는 거리가 있습니다.

---

## 3. 예시에서 추상 유머 전략을 뽑아 생성하는 연구

**3-1. Tikhonov & Shtykovskiy (2024) Humor Mechanics: Advancing Humor Generation with Multistep Reasoning.** ICCC 2024. [원문 확인] https://arxiv.org/abs/2405.07280 , https://arxiv.org/html/2405.07280
- 논문이 실제로 있습니다. 16000 OneLiners에서 사람 쌍대 비교로 상위 30개를 고른 뒤, GPT-4가 농담을 구성 요소로 분해하고 하나의 "정책(policy)" 프롬프트로 증류합니다. 생성 때는 주제 연상 20개 → 확장 → 조합 → 정책을 적용해 씁니다.
- 결과(웃김 1~5점): 0-shot GPT-4 2.56, 전체 방법 2.72, Reddit 사람 농담 2.38. "이미 아는 농담" 비율 27% → 18%. 저자 스스로 참신성 개선은 유의하지만 **웃김 개선은 근거가 약하다**고 씁니다. few-shot 기준선은 없습니다.
- 설계와의 관계: "예시 → 추상 정책 → 연상 기반 생성"이라는 우리 L0~L2 구조와 가장 가까운 선행 연구입니다. 동시에 추상 정책의 효과가 주로 **참신성**에 있고 웃김은 조금이라는 점은 우리 기대를 낮춰야 할 근거입니다.

**3-2. Turgeman, Shani, Shahaf (2025) One Joke to Rule them All? On the (Im)possibility of Generalizing Humor.** arXiv 2508.19402. [원문 확인: 초록] https://arxiv.org/abs/2508.19402
- 유머 유형 4종 사이 전이 실험에서 본 적 없는 유형에 최대 75% 정확도, 학습 출처가 다양할수록 전이가 1.88~4.05% 좋아졌습니다.
- 설계와의 관계: 유형을 넘는 공통 구조(L0)가 어느 정도 있다는 간접 근거입니다. 판별 과제이고 생성은 아닙니다.

**3-3. Toplyn & Amir (2025) Can AI Make Us Laugh? Comparing Jokes Generated by Witscript and a Human Expert.** CHum 2025 (ACL), pp. 71–78. [원문 확인: 초록] https://aclanthology.org/2025.chum-1.8
- 코미디 작가가 만든 농담 작성 알고리즘(기호)을 LLM이 실행하는 시스템이 실제 관객 웃음에서 전문 작가와 비슷했습니다.
- 설계와의 관계: "사람이 쓴 절차 규칙 + LLM 실행"이 통한다는 사례입니다. 저자가 시스템 개발자 본인이라는 점은 감안해야 합니다.

few-shot 예시가 유머에서 표면 모방을 일으킨다는 **유머 특정 실험은 찾지 못했습니다.** 1-4, 1-5(일반 ICL)와 우리 관찰이 근거의 전부입니다. 보고서에서는 "일반 ICL 연구와 같은 방향의 관찰"로 낮춰 써야 합니다.

---

## 4. 골격(L0)의 유머 이론 근거

**4-1. Suls, J. M. (1972) A two-stage model for the appreciation of jokes and cartoons: An information-processing analysis.** In Goldstein & McGhee (Eds.), The Psychology of Humor, pp. 81–100. Academic Press. DOI 10.1016/b978-0-12-288950-9.50010-9. [메타데이터만] https://api.crossref.org/works?query.bibliographic=Suls+two-stage+model
- 1단계에서 결말이 앞과 안 맞는 불일치를 알아채고, 2단계에서 그 불일치를 말이 되게 하는 규칙을 찾을 때 웃깁니다(2차 자료 요약).
- 설계와의 관계: "불일치 → 마지막 연결은 보는 사람에게 맡긴다"는 L0의 직접 근거입니다. 해소를 시청자가 하게 해야 2단계가 일어납니다.

**4-2. Raskin, V. (1985) Semantic Mechanisms of Humor.** Springer(Reidel), Synthese Language Library 24. 장 "Semantic Theory of Humor" DOI 10.1007/978-94-009-6472-3_4. [메타데이터만]
- 텍스트가 서로 대립하는 두 스크립트와 동시에 맞을 때 유머가 생긴다는 스크립트 이론입니다(2차 자료 요약).
- 설계와의 관계: L0의 "이중 노출(두 의미가 한 줄에 겹침)"과 "틀"의 근거입니다.

**4-3. Attardo & Raskin (1991) Script theory revis(it)ed: joke similarity and joke representation model.** HUMOR 4(3-4), 293–348 (Crossref 기준; 흔히 293–347로 인용). DOI 10.1515/humr.1991.4.3-4.293. [메타데이터만]
- GTVH: 스크립트 대립, 논리 기제, 상황, 대상, 서술 전략, 언어의 6개 지식 자원으로 농담을 표현합니다(2차 자료 요약).
- 설계와의 관계: L1 "기제"는 GTVH의 논리 기제, L2 "지식 틀"은 상황·대상, 표면 형식(어미·길이)은 "언어" 층에 해당합니다. 우리 관찰(예시가 언어 층만 옮겨 감)을 GTVH 용어로 "가장 얕은 자원만 전이됐다"고 설명할 수 있습니다. 이것은 우리 해석입니다.

**4-4. McGraw & Warren (2010) Benign violations: Making immoral behavior funny.** Psychological Science 21(8), 1141–1149. 저장소 `citation_check.md`에서 확인된 문헌이라 다시 열지 않았습니다. https://doi.org/10.1177/0956797610376073
- 설계와의 관계: L3 "청중 보편성"에서 위반의 세기를 조절하는 근거입니다.

**4-5. 익숙함·반복과 웃김**
- **Pistole & Shor (1979)** A Multivariate Study of the Effect of Repetition on Humor Appreciation as Qualified by two Social Influence Factors. Journal of General Psychology 100(1), 43–51. [메타데이터만] 검색 요약상 실수 장면 25개를 반복해 들려주면 웃음이 줄었고, 혼자보다 집단에서 더 자주 줄었습니다. 원문은 열지 못했습니다.
- **Topolinski (2014)** A processing fluency-account of funniness: Running gags and spoiling punchlines. Cognition and Emotion 28(5), 811–820. [메타데이터만 + 초록은 검색 요약] 펀치라인 단어를 15분 또는 1분 전에 미리 보여주면 **더 웃겼고**, 바로 직전에 보여주면 덜 웃겼습니다. 처리 유창성(쉽게 처리될수록 웃김)으로 설명합니다.
- **Gorenz & Schwarz (2026)** JESP 127, 104970. 저장소에서 확인된 문헌. 밈을 자주 본 사람일수록 밈을 더 웃기게 평가했고, 그 연결의 약 절반을 처리 유창성이 설명했습니다.
- 설계와의 관계: **연구자 직관을 일부 반박합니다.** "같은 농담의 반복"은 웃김을 줄이지만(Pistole & Shor), "익숙한 재료·장르"는 오히려 웃김을 올립니다(Topolinski, Gorenz & Schwarz). 즉 L3 트렌드는 "새로움"보다 "청중이 이미 아는 재료를 새로 조합"하는 쪽이어야 하고, 생성된 제목끼리 같은 밈 틀을 반복하는 것만 피하면 됩니다.

---

## 5. 공유 지식(공통 기반)과 최신성

**5-1. Flamson & Barrett (2008) The encryption theory of humor: A knowledge-based mechanism of honest signaling.** Journal of Evolutionary Psychology 6(4), 261–281. [2차 확인] 원문은 403. 서지는 Smaldino, Flamson, McElreath (arXiv 1511.04788) 참고문헌에서 확인 https://ar5iv.arxiv.org/html/1511.04788 . 내용은 Flamson & Bryant의 UCLA 포스터 원문에서 확인 https://bec.ucla.edu/wp-content/uploads/sites/108/2020/07/TF_AAA_2009_Poster.pdf
- 농담은 여러 해석 줄기를 갖고, 그중 하나는 공유된 사전 정보("열쇠")가 있어야만 풀립니다. 열쇠가 없으면 표면 뜻만 보입니다. 포스터의 브라질 농촌 현장 자료에서는 농담 대부분(78.95%)이 지역 집단만 아는 지식에 기대고 있었습니다.
- 설계와의 관계: L0 "마지막 연결은 보는 사람에게"와 L2 "공통 지식"을 한 이론으로 묶어 줍니다. 열쇠가 너무 좁으면(본인만 아는 지식) 아무도 못 풀고, 너무 넓으면 해독할 것이 없습니다. L3의 "청중 보편성" 층이 바로 열쇠의 폭을 정하는 층입니다.

**5-2. Vu et al. (2023) FreshLLMs: Refreshing Large Language Models with Search Engine Augmentation.** arXiv 2310.03214 (페이지에 게재처 표기 없음). [원문 확인: 초록] https://arxiv.org/abs/2310.03214
- 모델 크기와 상관없이 빨리 바뀌는 지식에서 약하고, 최신 검색 결과를 프롬프트에 넣는 FreshPrompt가 이를 크게 보완합니다. 넣는 근거의 수와 순서도 성능에 영향을 줍니다.
- 설계와의 관계: 사전학습 시점 이후의 유행어·밈은 모델이 모르므로 L3를 매일 밤 갱신해 넣는 것이 정당합니다. 넣는 양과 순서를 통제 변수로 기록해야 한다는 시사점도 있습니다. QA 연구라 유머에 대한 직접 근거는 아닙니다.

유머 생성에서 "최신 트렌드를 검색해 넣으면 더 웃기다"를 직접 검증한 연구는 **찾지 못했습니다.** Witscript가 뉴스 문장을 입력받아 시사 농담을 만들지만, 최신성 유무를 비교한 실험은 아닙니다.

---

## 연구자 직관과 어긋나거나 조심해야 할 근거

1. **추상이 항상 원예시보다 낫지는 않습니다.** ExpeL에서 ALFWorld는 원궤적이 통찰보다 나았고, 둘을 함께 쓸 때 가장 좋았습니다. FEVER 전이에서도 예시를 조금 곁들인 쪽이 나았습니다(70% 대 65%). AWM에서도 추상화 정도 자체의 차이는 작았습니다. "L4를 생성 때 완전히 빼는 것"이 최선이라는 근거는 없습니다. 형식이 다양한 소수 예시를 섞는 조건을 대조군으로 두는 것을 고려할 만합니다.
2. **추상 정책의 효과는 주로 참신성이었습니다.** Humor Mechanics에서 웃김은 2.56 → 2.72로 조금, "아는 농담" 비율은 크게 줄었습니다. 우리 투표에서도 "다양해졌다"와 "더 웃기다"는 따로 나올 수 있습니다.
3. **익숙함이 웃김을 올립니다.** 처리 유창성 연구(Topolinski 2014, Gorenz & Schwarz 2026)는 익숙한 재료가 더 웃기다고 보고합니다. "새롭게"가 아니라 "익숙한 것을 새로 겹치게"가 맞는 목표입니다.
4. **기본 LLM 유머가 이미 사람만큼 웃기다는 결과도 있습니다.** Gorenz & Schwarz (2024, PLOS ONE)와 Toplyn & Amir (2025). 이 경우 하네스 효과의 여지가 작아 차이가 안 보일 수 있습니다.
5. **작은 모델은 정제된 기억도 못 씁니다**(Dynamic Cheatsheet의 GPT-4o-mini). 생성 모델을 바꾸면 층위 스킬의 효과가 사라질 수 있습니다.

## 확인하지 못한 것

- Suls 1972, Raskin 1985, Attardo & Raskin 1991: 서지(Crossref)만 확인, 본문 미확인. 내용 요약은 2차 자료 기준입니다
- Flamson & Barrett 2008: 원문 미확인(2차 인용 + 같은 저자 포스터 원문). "배경 정보가 있으면 더 웃기다"는 실험실 결과는 대중 기사에서만 봤으므로 인용하지 않습니다
- Pistole & Shor 1979, Topolinski 2014: 서지만 확인, 결과는 검색 요약 기준
- Doshi & Hauser: Science Advances 페이지는 403, arXiv판으로 확인
- Ali et al. 2024의 EACL 2026 Findings 게재, AWM의 정식 게재처: 미확인
- 유머에서 few-shot 예시가 표면 모방을 일으킨다는 직접 실험, 최신 트렌드 검색이 웃김을 올린다는 직접 실험: 찾지 못했습니다
