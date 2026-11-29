# LLM 유머(이미지 캡션 유머) 품질·다양성 개선 기법 리서치 노트

> 범위: 제목학원 / 大喜利·Bokete / New Yorker Caption Contest(NYCC)형 이미지 캡션 유머. 대상 프로젝트는 10일짜리 학생 프로젝트로 Claude를 프롬프팅만으로 쓴다(파인튜닝 없음, 서로 독립된 `claude -p` 세션은 여러 개 돌릴 수 있음).
> 표기: [검증] = 원문(abstract/HTML/PDF)을 직접 열어 확인함. [미검증] = 검색 스니펫이나 2차 요약으로만 확인함.
> 조사일: 2026-11-29

## 1. NYCC 벤치마크: LLM과 인간의 캡션 재미 비교, 그리고 효과가 있었던 방법

### Takeaway
최상위 LLM(Claude-3-Opus)도 사람 상위 10개 캡션을 이기지 못했다. 전문가 기준으로는 1.6%만 이겼고, 크라우드 기준으로는 35.4%를 이겼다. 하지만 GPT-4 judge는 같은 출력을 54.4% 승률로 매겨 크게 과대평가했다. 소형 모델에 SFT, RLHF, DPO, BoN을 적용해도 이득은 작았다. 대신 "이미지를 텍스트로 정리한 기술(설명)"을 넣고 "후보를 많이 생성"하는 프롬프트가 기본 레시피였다.

### Cited Findings
- **Hessel et al., "Do Androids Laugh at Electric Sheep?" (ACL 2023, Best Paper)** [검증]: 과제는 세 가지다(캡션-만화 매칭, 우승 캡션 식별, 왜 웃긴지 설명). 매칭에서 최고 멀티모달 모델은 인간보다 약 30%p 낮았다. 정답 장면 기술(ground-truth descriptors)을 줘도 인간이 쓴 설명이 few-shot GPT-4의 설명보다 2/3 이상의 비교에서 선호됐다. — [arXiv 2209.06293](https://arxiv.org/abs/2209.06293)
- **Zhang et al., "Humor in AI: Massive Scale Crowd-Sourced Preferences and Benchmarks for Cartoon Captioning" (arXiv 2406.10522, 2024; v2 2024-12, NeurIPS 2024 D&B로 알려져 있으나 페이지에 venue 표기는 없음)** [검증]: 콘테스트 365회, 캡션 약 220만 개, 평점 2억 8,400만 건(콘테스트 #530–895)으로 구성된다. — [arXiv HTML v2](https://arxiv.org/html/2406.10522v2)
  - GPT 기반 group 평가에서 Top-10 대비 승률(Overall)은 Claude-3-Opus 54.40%, GPT-4o 44.51%, GPT-4o Vision 42.31%, GPT-3.5 33.52%였다. 같은 평가에서 Mistral-7B는 0-shot 4.95%, SFT 3.85%, RLHF 8.79%, BoN 6.59%, DPO 9.34%였다. — [같은 출처](https://arxiv.org/html/2406.10522v2)
  - **사람 평가(Table 4)**: Claude-3-Opus 캡션이 Top-10보다 선호된 비율은 전 New Yorker 만화 편집자(전문가) 기준 1.6%, 크라우드워커 기준 35.4%였다. 본문에는 34%로 적혀 있어 표와 불일치한다. — [같은 출처](https://arxiv.org/html/2406.10522v2)
  - BoN(후보 50개 중 reward model로 상위 10개 선택)은 Overall 승률을 올렸지만 Best Pick 승률은 올리지 못했고, **다양성을 낮췄다**. PPO/RLHF는 RM 점수만 올라가고 승률은 따라오지 않았다(reward hacking 양상). DPO는 Best Pick을 확실히 개선했다. SFT는 오히려 성능을 떨어뜨렸다. — [같은 출처](https://arxiv.org/html/2406.10522v2)
  - Humor reward model 정확도(Top-10 vs 하위 캡션 쌍 판별)는 74% 안팎이었다(Eurus-RM-7B 74.18%, RM-Mistral-7B 74.05%). — [같은 출처](https://arxiv.org/html/2406.10522v2)
  - LLM judge 신뢰도(Top-10 vs #1000–1009 구분 정확도): pairwise GPT-4-Turbo 67%, group Overall GPT-4-Turbo(텍스트 기술 입력) 77.5%, GPT-4o-vision(이미지 입력) 74%였다. 인간 전문가는 94.28%, 크라우드워커는 59.23%였다. **pairwise보다 group 비교가 더 안정적**이었고, 이미지를 직접 주는 것이 판정 정확도를 높이지 못했다. GPT 계열은 **A 위치를 선호하는 편향**이 강해서 저자들이 검증셋으로 임계값을 보정했다. — [같은 출처](https://arxiv.org/html/2406.10522v2)
  - 생성 프롬프트: "세련된 New Yorker 독자" 페르소나로 캡션 10개를 설명과 함께 생성하게 했다. 등장인물 대화를 상상하고 "non-obvious connection"을 찾으라고 지시했다. 입력에는 GPT-4o가 만든 장면 기술(canny/uncanny/location/entities)을 넣었다. 디코딩은 temperature 0.7, top-p 0.95였다. — [같은 출처](https://arxiv.org/html/2406.10522v2)
- **HumorBench (arXiv 2507.21476, 2025)** [미검증, 스니펫]: NYCC와 Cartoonstock의 만화-캡션 쌍 약 300개로 joke *설명*을 루브릭 채점한다. 저자들은 test-time scaling(추론 늘리기)의 효과가 엇갈린다고 보고했다. — [arXiv 2507.21476](https://arxiv.org/html/2507.21476v1)

### Inferences
- 프롬프트만 쓰는 프로젝트라면 "이미지를 먼저 텍스트 기술로 정리(특히 'uncanny' 요소, 즉 무엇이 이상한지) → 캡션 10개 이상 생성" 구조가 NYCC 논문의 기본 파이프라인과 같고, 바로 적용할 수 있다.
- LLM judge만으로 "사람 수준에 도달했다"고 주장하면 안 된다. 같은 출력이 GPT judge로는 54% 승률, 전문가 기준으로는 1.6%였다. 최종 평가는 사람 투표(사이트 평점)로 해야 한다.
- LLM judge를 쓸 경우 pairwise 대신 묶음(group) 비교를 하고, A/B 순서를 바꿔 두 번 판정해 위치 편향을 상쇄해야 한다.

### Gaps
- Zhang et al. 2024의 정식 게재 venue는 페이지에서 확인하지 못했다(NeurIPS 2024 D&B라는 기억은 미검증).
- 2025–2026년에 나온 NYCC 기반 생성 개선 논문(예: 추론 모델, Claude 4 계열 결과)은 이번 조사에서 찾지 못했다.

## 2. Oogiri/Bokete 연구: CLoT, Oogiri-Master, 2025–2026 일본어 유머 연구의 생성 전략

### Takeaway
CLoT(CVPR 2024)는 "연상의 도약"을 학습시키는 파인튜닝 방법이라 프롬프트 전용 프로젝트에는 아이디어만 빌려올 수 있다. 2025년 다차원 평가 연구는 LLM 大喜利가 사람의 하위~중위 수준이라고 보고했다. 또 LLM judge는 Novelty(참신성)를, 사람은 Empathy(공감)를 가장 중시한다는 차이를 발견했다. 제목학원형 캡션에서는 "공감(아 이거 나야)" 축을 명시적으로 넣어야 한다는 근거가 된다.

### Cited Findings
- **Zhong et al., CLoT "Let's Think Outside the Box: Exploring Leap-of-Thought in LLMs with Creative Humor Generation" (arXiv 2312.02439, CVPR 2024)** [검증, 단 venue는 arXiv 페이지에 없음]: 이 연구는 Oogiri-GO 데이터셋을 공개했다. 13만 개 이상의 샘플로 구성된 멀티모달·다국어 大喜利 데이터다. 방법은 두 단계다. (1) Oogiri-GO를 LoT 지향 instruction 데이터로 바꿔 생성과 판별(discrimination)을 함께 학습시킨다. (2) "explorative self-refinement" 단계에서는 서로 무관해 보이는 개념 사이의 평행 관계를 탐색해 새 데이터를 만들고, 좋은 샘플만 골라 다시 학습한다. 저자들은 기존 LLM 대부분이 大喜利에서 LoT 능력이 부족하다고 보고했다. — [arXiv 2312.02439](https://arxiv.org/abs/2312.02439)
- **Sakabe et al., "Assessing the Capabilities of LLMs in Humor: A Multi-dimensional Analysis of Oogiri Generation and Evaluation" (arXiv 2511.09133, 2025-11; AAAI 게재로 보이는 OJS 링크가 검색됨)** [검증: abstract]: 기존 大喜利 데이터셋에 새 출처와 LLM 생성 응답을 추가했다. 사람이 6개 차원(Novelty, Clarity, Relevance, Intelligence, Empathy, Overall Funniness)을 5점 척도로 평가했다. LLM 생성물은 **사람 하위~중위 tier 사이**였고, **Empathy가 특히 부족했다**. 상관 분석 결과 LLM judge는 Novelty를, 사람은 Empathy를 가장 무겁게 반영했다. — [arXiv 2511.09133](https://arxiv.org/abs/2511.09133); [AAAI OJS PDF](https://ojs.aaai.org/index.php/AAAI/article/download/40567/44528)
  - 평가 대상 모델이 GPT-4.1, Gemini 2.5 Pro, Claude Sonnet 4이고 Gemini 2.5 Pro가 가장 강했다는 내용 [미검증, 검색 요약에만 있음]. — [arXiv PDF](https://arxiv.org/pdf/2511.09133)
- **Murakami et al., "Oogiri-Master: Benchmarking Humor Understanding via Oogiri" (arXiv 2512.21494, 2025-12)** [미검증, 스니펫]: *생성*이 아니라 *이해* 벤치마크이고, 생성은 future work로 남겼다. Bokete 추천(upvote) 신호를 평가 기준으로 쓰는 데는 방법론적 한계가 있다고 지적했다. — [arXiv 2512.21494](https://arxiv.org/pdf/2512.21494)
- **"Who Laughs with Whom? Disentangling Influential Factors in Humor Preferences across User Clusters and LLMs" (arXiv 2601.03103, 2026)** [미검증, 제목만 확인]: 사용자 클러스터별 유머 선호 차이를 다룬다. — [arXiv 2601.03103](https://arxiv.org/html/2601.03103v2)

### Inferences
- CLoT의 "먼저 연상을 멀리 뻗고 → 그다음 판별해 고르기"는 프롬프트 체인으로 흉내낼 수 있다. 예를 들어 "이미지 요소에서 무관한 개념 10개를 연상 → 각 개념과 이미지를 잇는 연결고리 → 캡션" 순서다. 다만 CLoT의 이득은 파인튜닝에서 나온 것이라 프롬프트 버전의 효과는 검증되지 않았다.
- LLM judge가 Novelty를 과대평가한다면, LLM으로 후보를 rerank할 때 "기발하지만 공감이 안 되는" 캡션이 위로 올라올 위험이 있다. judge 루브릭에 공감·상황 공유("다들 겪어본 상황인가") 항목을 명시적으로 넣는 것이 근거 있는 보정이다.

### Gaps
- CLoT의 정량 결과(기준 모델 대비 수치, 사람 평가)는 abstract에 없었고 본문은 열지 못했다.
- 2511.09133의 구체 점수표와 모델별 수치는 확인하지 못했다.
- 일본어 프롬프트 기반(파인튜닝 없는) 大喜利 생성 전략을 비교한 2025–2026 논문은 찾지 못했다.

## 3. 다양성 방법: Verbalized Sampling, temperature/min-p, 페르소나·멀티에이전트, Artificial Hivemind, 모델 혼합

### Takeaway
Artificial Hivemind(NeurIPS 2025 D&B Oral)는 temperature나 min-p만으로는 모델 내부 반복과 모델 간 동질화를 해결하지 못한다고 보였다. 프롬프트 전용으로 가장 근거가 강한 방법은 **Verbalized Sampling(ICML 2026)**이다. "확률과 함께 5개, 확률이 낮은 tail에서 뽑아라"라고 시키는 방식이고, 농담 과제에서 사람이 평가한 다양성이 1.83에서 3.01(4점 척도)로 올랐다. 서로 독립된 세션을 여러 번 돌리는 것만으로는 같은 답이 반복된다.

### Cited Findings
- **Jiang et al., "Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond)" (NeurIPS 2025 Datasets & Benchmarks, Oral)** [검증] — [arXiv HTML](https://arxiv.org/html/2510.22954); [NeurIPS](https://neurips.cc/virtual/2025/oral/121422)
  - **모델 내부 반복**: 질의당 50개 응답(100개 질의)을 생성했다. top-p 0.9, T=1.0에서는 79%의 질의가 응답 간 평균 유사도 0.8을 넘었다. min-p(0.1, T=2.0)를 써도 쌍의 81%가 0.7을, 61.2%가 0.8을 넘었다. min-p는 극단적 반복(0.9 이상)만 줄였고, temperature를 더 올리면 텍스트가 붕괴했다.
  - **모델 간 동질화**: 25개 모델(전체 70개 이상)에서 서로 다른 모델 응답 간 평균 유사도가 71–82%였다. 예를 들어 DeepSeek-V3와 qwen-max는 0.82, DeepSeek-V3와 GPT-4o는 0.81이었다. 시간에 대한 은유를 물으면 25개 모델이 "시간은 강(river)"과 "시간은 직조공(weaver)"이라는 두 클러스터로 수렴했다.
  - 저자들은 디코딩 조정만으로는 부족하고 학습 단계의 해법이 필요하다고 보았다. 앙상블은 직접 실험하지 않았다.
  - **Judge 보정**: Infinity-Chat의 인간 주석은 31,250건(항목당 25명)이다. 품질이 비슷한 응답들이나 사람들끼리 선호가 갈리는 항목에서는 LM, reward model, LM judge와 사람의 상관이 떨어졌다.
- **"The Multilingual Artificial Hivemind" (NeurIPS 2026)** [미검증, 스니펫]: 23개 모델, 13개 언어에서 hivemind 효과가 "널리 퍼져 있지만 언어마다 정도가 다르다". — [NeurIPS 2026](https://neurips.cc/virtual/2026/164689)
- **Zhang et al., "Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity" (arXiv 2510.01171, ICML 2026 / PMLR v306)** [검증] — [arXiv HTML v3](https://arxiv.org/html/2510.01171v3); [PMLR](https://proceedings.mlr.press/v306/zhang26hy.html)
  - 원인 진단: 선호 데이터에 담긴 사람의 typicality bias(전형적인 텍스트를 선호하는 경향) 때문에 정렬 이후 mode collapse가 생긴다.
  - 방법은 학습이 필요 없는 프롬프트다. 변형은 세 가지다. VS-Standard는 "Tell 5 jokes with their probabilities", VS-CoT는 단계별로 생각한 뒤 5개, VS-Multi는 "Tell 5 more"로 여러 턴을 이어간다. tail 샘플링은 "각 확률 < 0.10"처럼 임계값을 둔다.
  - 창작 과제에서 다양성이 direct prompting 대비 1.6–2.1배였다. **사람이 평가한 농담 다양성(1–4점)은 Direct 1.83, Sequence 2.93, VS-Standard 3.01**이었다(주석자 일치도 0.86).
  - 확률 임계값을 낮출수록 다양성이 올라갔다. temperature와 함께 쓰면 다양성-품질 trade-off가 더 좋아졌다. 더 강한 모델일수록 이득이 컸다.
  - Claude-3.7-Sonnet과 Claude-4-Sonnet도 실험 대상에 포함됐다.
  - 주의: "Sequence"(그냥 한 번에 5개 나열)만 해도 농담 다양성이 1.83에서 2.93으로 크게 올랐다. 이득의 대부분은 "한 호출에서 여러 개를 생성하는 것"에서 나오고, VS의 추가 이득은 0.08로 작다.
- **K-Humor (Findings of EMNLP 2026)** [검증, PDF 본문]: Distinct-n과 self-BLEU를 보조 다양성 지표로 썼다. — [ACL Anthology](https://aclanthology.org/2026.findings-emnlp.1936/)
- **lmfaoooo (SemEval-2026 Task 1)** [검증: abstract]: 후보 풀을 다양하게 만들기 위해 multi-step prompting, **model ensembling**, diversity-oriented decoding을 함께 썼다(자세한 내용은 4번 항목). — [arXiv 2606.00022](https://arxiv.org/abs/2606.00022)

### Inferences
- `claude -p`를 독립 세션으로 N번 돌려 각각 1개씩 받으면 Hivemind 결과상 거의 같은 캡션이 반복될 가능성이 크다. 그보다 "한 호출에서 여러 개(+확률, tail)"를 받고, 세션마다 다른 각도나 페르소나를 넣어 시드를 분산하는 편이 근거에 맞다.
- 모델 간 동질화도 71–82%로 높기 때문에, 모델을 섞는 것은 보조 수단일 뿐 그것만으로 해결되지는 않는다. Claude만 쓰는 프로젝트라면 프롬프트 단의 각도 분산(연상어·관점·형식 제약)이 더 중요하다.
- 모델 출력의 다양성을 재려면 임베딩 코사인 유사도나 self-BLEU, Distinct-n을 쓰면 된다. 캡션 쌍의 평균 유사도를 "기본 vs harness" 조건별로 보고하면 hivemind 완화를 정량적으로 보일 수 있다.

### Gaps
- 페르소나나 멀티에이전트 브레인스토밍의 다양성 효과를 *유머 과제에서* 정량 비교한 논문은 이번 조사에서 찾지 못했다(K-Humor는 품질 위주로 보고).
- VS의 농담 과제 *품질* 수치는 그림에만 있어 확인하지 못했다.
- 한국어에서 hivemind가 어느 정도인지는 Multilingual Hivemind 본문을 열지 못해 확인하지 못했다.

## 4. 많이 생성한 뒤 rerank: best-of-N, 인간 투표 기반 reward model, LLM judge의 위험

### Takeaway
"많이 생성하고 고르기"는 SemEval-2026 유머 생성 과제에서 1위를 한 전략이고, HumorSkills에서도 핵심 구성요소다. 다만 고르는 기준이 사람의 pairwise 선호에서 학습되어야 효과가 있었다. LLM judge는 (a) 위치 편향, (b) Novelty 과대평가, (c) 인간 대비 과대평가 문제가 있다. K-Humor에서 GPT-5 judge는 시스템이 사람 농담을 62%로 이긴다고 했지만, 실제 사람 평가에서는 44%였다. NYCC BoN은 다양성을 줄였다.

### Cited Findings
- **Tikhonov & Ivanov, "lmfaoooo at SemEval-2026 Task 1: Humor Is an Audience. Preference Modeling for Constrained Humor Generation" (arXiv 2606.00022, SemEval 2026)** [검증: abstract]: 다양한 후보 풀을 만든 뒤(multi-step prompting, 모델 앙상블, 다양성 디코딩) **절대 점수가 아니라 사람의 pairwise 비교로 학습한 선호 모델**로 하나를 골랐다. 선호 모델은 "독자"를 근사하도록 설계했다. SemEval-2026 Task 1(MWAHAHA)에서 **영어·중국어 1위, 스페인어 2위**를 했다. Humor Arena 프로토타입에서 모은 pairwise 인간 판단 2.5K건을 공개했다. abstract에는 구체 수치와 ablation이 없다. — [arXiv 2606.00022](https://arxiv.org/abs/2606.00022)
- **NYCC BoN (Zhang et al. 2024)** [검증]: 후보 50개를 RM으로 골라 Top-10을 만들면 Overall 승률은 올라가지만(0-shot 4.95%에서 6.59%) Best Pick은 개선되지 않았고 다양성이 떨어졌다. RM 정확도는 약 74%가 상한이었다. — [arXiv 2406.10522v2](https://arxiv.org/html/2406.10522v2)
- **HumorSkills의 rerank** [검증]: 후보 30개를 만들고, Gen Z 특화로 파인튜닝한 GPT-4o judge가 상위 5개를 골랐다. — [arXiv 2502.07981 HTML](https://arxiv.org/html/2502.07981)
- **HumorRank (Ajayi & Mitra, arXiv 2604.19786, 2026)** [검증: abstract]: GTVH(General Theory of Verbal Humor)에 기반한 LLM judge(Llama 3.3 70B, Qwen 2.5 72B)로 pairwise 비교를 하고, Adaptive Swiss 토너먼트와 Bradley-Terry로 순위를 냈다. judge 간 Kendall τ는 0.889였다. 유머 품질은 모델 크기보다 incongruity, conciseness, escalation, absurdity 같은 메커니즘을 얼마나 잘 다루느냐와 연동됐다. 특화 파인튜닝 소형 모델이 대형 모델과 비슷한 성능을 냈다. — [arXiv 2604.19786](https://arxiv.org/abs/2604.19786)
- **LLM judge 위험 증거**
  - NYCC: Claude-3-Opus의 Top-10 대비 승률은 GPT judge 기준 54.4%, 사람 전문가 기준 1.6%, 크라우드 기준 35.4%였다. GPT의 A 위치 편향도 확인됐다. — [arXiv 2406.10522v2](https://arxiv.org/html/2406.10522v2)
  - K-Humor: GPT-5 pairwise judge 기준 K-Humor가 사람 농담을 **62%** 이겼지만(CI 0.48–0.74), 한국어 원어민 30명의 pairwise 평가에서는 **44%**였다(CI 0.38–0.50). 사람 Likert의 평가자 간 일치도는 Krippendorff α=0.124로 낮았다. — [K-Humor PDF](https://aclanthology.org/2026.findings-emnlp.1936.pdf)
  - Oogiri: LLM judge는 Novelty를, 사람은 Empathy를 중시한다. — [arXiv 2511.09133](https://arxiv.org/abs/2511.09133)
  - Hivemind: 품질이 비슷한 후보끼리나 선호가 갈리는 항목에서 judge와 RM의 인간 상관이 떨어진다. rerank가 실제로 필요한 상황이 바로 이 경우다. — [arXiv 2510.22954](https://arxiv.org/html/2510.22954)

### Inferences
- 파인튜닝 예산이 없으면 "사람 투표로 학습한 RM"을 만들기 어렵다. 대신 (1) 이미 사이트에서 모은 사람 평점을 few-shot 예시(높은 점수 vs 낮은 점수 캡션)로 judge 프롬프트에 넣거나, (2) LLM judge는 "명백히 실패한 후보 걸러내기"(이해 불가, 이미지와 무관)에만 쓰고 최종 선택은 다양성을 유지하는 방향(유사 후보 중복 제거 후 상위 k개)으로 하는 것이 위험을 줄이는 방법이다.
- judge를 쓸 때는 A/B 순서를 바꿔 두 번 판정하고, group 비교와 토너먼트(Swiss와 BT)를 쓰는 것이 문헌상 더 안정적이다. 서로 독립된 `claude -p` 세션을 judge로 여러 개 돌려 다수결을 내면 judge 분산을 줄일 수 있다. 다만 judge들 사이의 상관(hivemind) 때문에 편향 자체는 상쇄되지 않는다.
- 프로젝트 보고서에서는 LLM judge 점수와 사람 평점이 어긋나는 것 자체를 하나의 발견으로 제시할 수 있다(K-Humor와 NYCC가 선례).

### Gaps
- lmfaoooo의 구체 ablation(앙상블, 다단계 프롬프트 각각의 기여)과 수치는 abstract에 없었고, PDF는 압축되어 읽지 못했다.
- 공개 humor reward model(예: HumorDB)을 바로 가져다 쓸 수 있는지는 확인하지 못했다. HumorDB를 직접 검색하지 않았다.
- SemEval-2026 Task 1 overview 논문의 참가팀 전체 경향은 확인하지 못했다.

## 5. 다단계 파이프라인: incongruity·연상 먼저 → punchline, 공유 지식 retrieval, HumorSkills, 한국어 유머 생성(K-Humor)

### Takeaway
프롬프트 전용으로 효과가 정량 검증된 다단계 구성은 두 가지다. **HumorSkills**(ICCC 2026)는 "장면 기술 → 웃긴 시각 요소 → 공감 가능한 상황·갈등 → 후보 30개 → judge가 5개 선택" 구조로, 사람 상위 캡션과의 차이를 0.08점까지 좁혔다. **K-Humor**(Findings EMNLP 2026)는 문화 에이전트, 청중 시뮬레이션, 편집 반복, **유사한 인간 농담 k=4개 retrieval(HDG)** 을 결합해 사람 평가에서 single-prompt baseline을 65%로 이겼다. 다만 두 시스템 모두 여전히 사람 작품에는 미치지 못한다.

### Cited Findings
- **Kim & Chilton, "HumorSkills: Cognitive, Social and Creative Skills for AI Humor Generation" (ICCC 2026, pp. 44–54; preprint arXiv 2502.07981)** [검증: preprint HTML. ICCC 판과 같은 논문인지는 제목으로만 판단] — [arXiv HTML](https://arxiv.org/html/2502.07981); [ACC bibliography](https://computationalcreativity.net/home/resources/bibliography/)
  - 파이프라인 1단계는 Visual Detail Extraction이다(GPT-4o가 피사체, 행동, 배경을 기술).
  - 2단계는 Visual Humor Ideation이다(표정, 은유 등 웃길 만한 시각 요소를 찾음).
  - 3단계는 Narrative & Conflict Extrapolation이다(학교, 직장, 연애처럼 Gen Z가 공감할 상황과 갈등을 그림에 따르면 10개 생성).
  - 4단계에서는 GPT-3.5 파인튜닝 모델이 시각 유머 기반 15개와 서사 기반 15개, 총 30개 후보를 만든다. 파인튜닝 데이터는 Instagram 상위 댓글 80개뿐이었다.
  - 5단계에서는 파인튜닝한 GPT-4o judge가 상위 5개를 고른다.
  - 결과(1–5점, mixed model): Instagram 연구(32명, 평가 6,015건)에서 HumorSkills 약 2.27, GPT-4o 단독 약 2.06(p<0.0001), 사람 상위 5개 캡션 약 2.35였다. 사람과의 차이 0.08은 p=0.053으로 유의하지 않았다. 카메라롤 사진 연구에서는 2.19 vs 1.90, 미술관 작품 연구에서는 2.18 vs 2.00이었다.
  - **ablation은 없다.** 저자 스스로 어떤 skill이 효과적인지 모르며, 함께 써야만 효과가 날 수도 있다고 적었다.
- **Park et al., "K-Humor: Dynamic Multi-Agent LLM Framework for Generation of Culturally Grounded Korean Jokes" (Findings of EMNLP 2026)** [검증: PDF 본문 일부] — [ACL Anthology](https://aclanthology.org/2026.findings-emnlp.1936/); [PDF](https://aclanthology.org/2026.findings-emnlp.1936.pdf); 코드: github.com/dxlabskku/k-humor
  - 구성: Cultural Awareness, Audience Simulation, Editing, Punchline 에이전트가 있고, 컨트롤러(bandit 최적화)가 반복 정제 루프를 돌린다. 내부 judge가 매 라운드 초안을 점수화한다.
  - **HDG(Human-Data-Grounded) retrieval**: 의미 유사도로 비슷한 인간 한국어 농담 top-k=4개를 검색해 punchline 생성에 few-shot으로 넣는다. 사실 정보가 아니라 "유머 예시"를 검색한다는 점에서 일반 RAG와 다르다.
  - 생성 모델은 gpt-4.1, 내부 judge는 gpt-4.1-mini, 평가 judge는 GPT-5다. Baseline은 gpt-4.1에 "농담 생성"을 한 번만 요청한 것이다.
  - LLM judge Likert Overall: Baseline 3.04, No-Iter 3.09, No-Culture 3.11, No-HDG 3.77, K-Humor 3.82, Human 4.31. Funny 항목은 Baseline 2.86, K-Humor 3.58, Human 4.13이었다. pairwise 승률은 Baseline 대비 71%, No-Iter 대비 67%, No-HDG 대비 60%, No-Culture 대비 58%였다. 이 judge 기준으로는 **반복 정제 루프를 뺐을 때 가장 크게 떨어졌다**.
  - 사람 평가(원어민 30명) Likert Overall은 Baseline 2.62, K-Humor 3.03, Human 3.46이었다. pairwise는 Baseline 대비 65%(n=251), Human 대비 44%(n=255)였다. 평가자 간 일치도는 α=0.124로 낮았다.
  - Funny, Surprise, Original 같은 창의성 핵심 차원에서는 사람이 여전히 확실히 앞섰다.
- **NYCC 생성 프롬프트**: "uncanny(이상한 점)" 기술을 먼저 넣고 "non-obvious connection"을 찾게 하는 것이 사실상 incongruity-first 구조다. — [arXiv 2406.10522v2](https://arxiv.org/html/2406.10522v2)
- **HumorRank**: 웃음 품질은 incongruity, conciseness, escalation, absurdity 메커니즘 숙련도와 연동된다. 메커니즘 태그를 judge 루브릭으로 쓸 수 있다는 근거다. — [arXiv 2604.19786](https://arxiv.org/abs/2604.19786)
- 한국어 유머 *벤치마크*는 이번 검색에서 찾지 못했다. 관련 자원으로는 한국어 풍자 데이터셋(KoCoSa, Kocasm)과 신조어 벤치마크 KoNeoBench(Findings EMNLP 2026, arXiv 2609.19916)가 있다 [미검증, 스니펫]. — [KoNeoBench](https://arxiv.org/abs/2609.19916)

### Inferences
- 10일 프로젝트에 가장 바로 옮길 수 있는 조합은 HumorSkills와 K-Humor를 섞은 형태다. 순서는 다음과 같다. (1) 이미지 기술과 "이상한 점" 추출 → (2) 공감 상황 10개(학교, 직장, 연애, 한국 일상) → (3) **사이트에서 높은 평점을 받은 사람 제목이나 기존 제목학원 예시 중 비슷한 것 3–5개를 few-shot으로 넣기(HDG 방식)** → (4) 한 호출에 VS 형식으로 다수 후보 생성 → (5) 편집과 단축 패스 → (6) 중복을 제거한 뒤 judge로 거르기.
- K-Humor의 ablation(LLM judge 기준)은 반복 정제가 가장 중요하고 HDG 제거의 손실은 작게 보였다. 하지만 이것은 LLM judge 결과라서 사람 기준으로도 같은지는 알 수 없다.
- HumorSkills의 핵심 차이는 "서사·갈등(공감)" 단계로 보인다. 이는 Oogiri 연구의 "LLM은 Empathy가 부족하다"는 발견과 맞아떨어진다. 다만 ablation이 없으므로 어디까지나 추론이다.
- 한국어 제목학원은 짧은 한 줄과 밈·유행어 기반이 핵심이므로, 신조어 오용 위험(KoNeoBench가 다루는 문제)을 편집 단계에서 점검하는 것이 좋다.

### Gaps
- HumorSkills의 ICCC 2026 최종판 본문은 열지 못했다(preprint로 대체).
- K-Humor의 자동 다양성 지표(Distinct-n, self-BLEU) 수치와 부록의 프롬프트는 읽지 못했다.
- "연상 먼저, 그다음 punchline" 구조를 단일 프롬프트와 직접 비교한 *이미지 캡션* 연구는 찾지 못했다. 텍스트 농담 쪽 연구(예: Tikhonov의 humor-mechanics)는 열지 못했다.
- 밈·클리셰 같은 공유 지식을 retrieval해 이미지 캡션 유머를 개선한 연구는 HumorSkills와 K-Humor 외에 찾지 못했다.
