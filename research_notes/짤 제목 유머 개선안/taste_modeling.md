# 개인/소규모 crowd 유머 취향 모델링: 적은 라벨로 AI 캡션·사진 리랭킹

> 현재 상태: 캡션 pass/fail을 LLM 규칙 기반으로 예측하면 50개 중 46% 일치, κ≈-0.06. 사진 "funny potential"은 AI와 사용자 κ≈0.12 (53장).
> 예산: 10일, 사용자 라벨 약 100개, crowd 평점 약 1000개, Claude 프롬프팅과 소형 로컬 모델.
> 표기: 출처가 있는 수치만 Cited Findings에 넣었다. 확인하지 못한 것은 Gaps로 보냈다. Inferences는 내 추론이며 검증되지 않았다.

## Q1. LiteraryTaste(2025) 등 개인 선호 예측: few-shot LLM과 소형 학습 모델 비교, 라벨 수에 따른 정확도 변화

### Takeaway
개인 취향 예측에서는 개인 라벨로 직접 학습한 모델이 LLM 프롬프팅보다 확실히 낫다. LiteraryTaste 기준으로 pairwise 개인 선호를 예측할 때 fine-tuned ModernBERT는 약 76%(90쌍 학습), few-shot과 profile LLM은 55~62%였다. embedding+logistic regression은 15→90 샘플에서 54→63%로 가장 약했다. 반면 "집단 평균" 취향은 zero-shot LLM(68%)이 fine-tuned 모델과 비슷했다. 즉 LLM이 잘 맞히는 것은 평균 취향이고, 한 사람의 취향은 잘 맞히지 못한다.

### Cited Findings
- LiteraryTaste 데이터셋: 60명의 annotator가 각자 짧은 창작 텍스트 쌍 100개에 binary choice를 했고, 34문항 stated-preference 설문(인구통계 7문항 포함)을 함께 받았다 — [arXiv 2511.09310](https://arxiv.org/html/2511.09310v1)
- annotator 간 revealed-preference 일치도는 Fleiss κ 평균 0.1405(SD 0.10, 최소 -0.018, 최대 0.38)로 매우 낮다. 취향이 사람마다 크게 다르다는 뜻이다 — [arXiv 2511.09310](https://arxiv.org/html/2511.09310v1)
- 개인 선호 정확도(10-fold): full fine-tuned ModernBERT-large 약 0.758, NN(2층 4096, 임베딩+스타일 feature) 약 0.72, Logistic Regression(All features) 약 0.62~0.63, Decision Tree 약 0.51~0.54. 같은 과제에서 o4-mini는 synthetic profile 프롬프트로 약 0.615, few-shot(유사 예시/랜덤 예시)으로 약 0.555/0.56, Claude Sonnet 4 랜덤 few-shot은 약 0.55 — [arXiv 2511.09310](https://arxiv.org/html/2511.09310v1)
- 집단(aggregate) 선호 정확도: o4-mini zero-shot 약 0.68, ModernBERT FT 약 0.677으로 사실상 같다. LR은 약 0.50. 집단 선호에서는 few-shot 예시가 도움이 되지 않았고 때로는 정확도를 떨어뜨렸다 — [arXiv 2511.09310](https://arxiv.org/html/2511.09310v1)
- 학습 샘플 수(15/30/60/90쌍)에 따른 개인 정확도: FT 약 0.69→0.76, NN 약 0.64→0.72, LR 약 0.54→0.63, o4-mini synth는 약 0.61로 평탄. 90쌍에서도 곡선이 포화되지 않았다 — [arXiv 2511.09310](https://arxiv.org/html/2511.09310v1)
- stated preference(설문 응답)를 모델에 넣어도 이득이 거의 없었다. 가장 좋았던 Cross-LR-Weight가 0.624~0.634로, 설문 없이 FT한 0.757보다 낮다. LLM 프롬프트에 설문을 넣었을 때는 0.59~0.61 수준 — [arXiv 2511.09310](https://arxiv.org/html/2511.09310v1)
- 사용 feature: semantic 임베딩은 jina-embeddings-v4, style 임베딩은 별도 데이터로 fine-tune한 ModernBERT. 손실은 −log σ(r_chosen − r_rejected), 즉 Bradley-Terry 형태의 pairwise loss — [arXiv 2511.09310](https://arxiv.org/html/2511.09310v1)
- 개인화 reward model 분야의 일반론: 사용자별 파라미터(LoRA 등)를 처음부터 학습하는 방식은 few-shot에서 과적합으로 실패하기 쉽다는 지적이 있다. 그래서 공유 basis 위에 사용자 가중치만 학습하는 저차원 방식(LoRe), 비슷한 사용자의 임베딩을 모아 쓰는 방식(CoPL)이 제안됐다 — [LoRe arXiv 2504.14439](https://arxiv.org/pdf/2504.14439); [CoPL arXiv 2503.01658](https://arxiv.org/html/2503.01658v1); [Meta Reward Modeling arXiv 2601.18731](https://arxiv.org/html/2601.18731v1)

### Inferences
- 현재 46% / κ≈-0.06은 LiteraryTaste의 "LLM이 개인을 예측하는" 조건(55~62%)보다도 낮고 사실상 chance다. 규칙 프롬프트가 평균적인 "좋은 유머"를 모델링할 뿐 tastemaker 개인의 취향은 담지 못한다는 해석과 맞는다.
- 라벨 약 100개면 LiteraryTaste의 90쌍 구간과 규모가 비슷하다. 다만 이 프로젝트의 라벨은 pass/fail(pointwise)이고 텍스트도 한국어 짧은 캡션이다. 그래서 76% 같은 수치는 상한 참고치로만 봐야 한다. 10일 안에 ModernBERT full FT를 돌리기 어렵다면 현실적인 기대치는 임베딩+LR/작은 MLP로 약 60~70%다(추정).
- "LLM은 평균 취향에 강하다"는 결과는 crowd 1000개 평점을 예측하는 데는 LLM zero-shot도 쓸 만하다는 뜻이다. 다만 개인 예측에는 개인 라벨로 학습한 head가 필요하다.

### Gaps
- LiteraryTaste의 70% 이상 수치는 영어 창작 문단의 pairwise 과제 결과다. 한국어 짧은 유머 캡션의 pointwise pass/fail에 그대로 옮겨진다는 근거는 찾지 못했다.
- 50개, 100개 라벨에서의 정확한 수치는 없다(학습 크기는 15/30/60/90쌍만 보고됨).
- 본문 RQ5와 Appendix C(프롬프트 원문)는 읽지 못했다(페이지 일부만 fetch).

## Q2. 개인화 유머/주관성: Rosenbusch 2022, 개인화 유머 인식, perspectivist NLP, LLM-as-judge의 개인 정합성

### Takeaway
유머 평점의 분산은 "농담 자체"보다 "사람 × 농담 궁합"이 가장 많이 설명한다(Rosenbusch 2022). 예측 정확도를 끌어올리는 핵심 feature는 같은 사람의 과거 평점과 해당 농담의 crowd 평균이다. 성격·인구통계는 거의 기여하지 않는다(Rosenbusch & Visser 2023, binary 약 70~76%). LLM은 persona를 주더라도 개인/클러스터와의 정합이 약하다(r 0.3~0.6, 전체 사용자 대비 음의 상관까지 나옴). 그러니 "개인 bias + 아이템 crowd 평균 + 개인×아이템 상호작용"이라는 annotator-modeling 구조가 정석이다.

### Cited Findings
- Rosenbusch, Evans & Zeelenberg (Psychological Science 33(9), 2022): 사전등록 연구 5개(N 118~54,905)의 분산분해에서 perceiver 특성이 joke 특성보다 funniness 분산을 더 많이 설명했다. 가장 큰 몫은 perceiver × stimulus 상호작용이었다 — [VU Research](https://research.vu.nl/en/publications/the-relative-importance-of-joke-and-audience-characteristics-in-e/); [저자 요약](https://hannesrosenbusch.github.io/The-psychology-of-laughter)
- Rosenbusch & Visser (Scientific Reports 13:19035, 2023): XGBoost로 binary "good/bad joke" 예측. Study 1(N=5,473, 1인당 10개 평점)에서 정확도 0.642(설문 척도만), 0.687(평점 집계만), 0.705(둘 다). Study 2(N=5,502)에서는 0.737 / 0.668 / 0.760(AUC 0.738) — [PMC10624684](https://pmc.ncbi.nlm.nih.gov/articles/PMC10624684/)
- 같은 논문: 연속 평점의 test–retest 상관은 r=0.49(이론 상한)이고, binary 모델은 거의 상한에 도달했다. 가장 중요한 predictor는 같은 참가자의 과거 평점과 해당 농담에 대한 다른 사람들의 평점이었다. 성별, 나이, Big Five는 정확도를 거의 올리지 못했다. 저자들은 성격검사보다 과거 평점 기반 추천이 낫고, "audience tendency(과거 평점)에 집중하되 stimulus 평균 성과도 버리지 말라"고 권고한다 — [PMC10624684](https://pmc.ncbi.nlm.nih.gov/articles/PMC10624684/)
- Yeomans 등의 collaborative filtering 연구: 알고리즘이 사람이 가장 웃기다고 한 농담을 61% 맞혔고, 사람(지인 포함)은 57%였다 — [HBS Working Knowledge](https://www.library.hbs.edu/working-knowledge/it-s-no-joke-ai-beats-humans-at-making-you-laugh)
- Deng et al. (Findings EMNLP 2023) "You Are What You Annotate": annotator embedding과 annotation embedding을 학습해 개별 annotator 라벨을 예측한다. TID-8(humor 비교 포함) 중 humor와 GoEmotions에서 annotator embedding을 추가했을 때 가장 좋았다 — [ACL Anthology](https://aclanthology.org/2023.findings-emnlp.832); [arXiv 2305.14663](https://arxiv.org/abs/2305.14663v2)
- Perspectivist 관점: Plank (EMNLP 2022)는 label variation을 노이즈가 아닌 신호로 보자는 핵심 문헌이다. 최근 서베이는 Xu & Jurgens 2026 "Beyond Consensus" — [Plank 2022](https://www.aclweb.org/anthology/2022.emnlp-main.731.pdf); [arXiv 2601.09065](https://arxiv.org/html/2601.09065v1)
- Persona prompting의 효과는 작다. 페르소나 변수가 annotation 분산의 최대 9%를 설명하는 데이터에서도 prompting 이득은 평균 약 1%였다 — [Quantifying the Persona Effect, arXiv 2402.10811](https://arxiv.org/pdf/2402.10811). annotator 정보를 넣은 fine-tuning의 이득은 인구통계 자체보다 annotator별 행동을 학습한 데서 왔다 — [Beyond Demographics, arXiv 2502.20897](https://arxiv.org/html/2502.20897v1)
- 개인 레벨 ICL에서 예시가 매우 적을 때 zero-shot보다 성능이 떨어졌다가(early descent) shot 수를 늘리면 회복된다는 보고가 있다(iNews, 32-shot에서 44.4%) — 검색 요약 기반이고 원문은 확인하지 못함 — [arXiv 2410.11745](https://www.arxiv.org/pdf/2410.11745)
- "Who Laughs with Whom?" (2026, 일본 Oogiri): 276명, 투표 57,751개를 vote-history로 클러스터링했다(K=7, silhouette 0.025로 경계가 흐림). 전체 사용자 BTL 점수와 LLM의 상관은 GPT-5.1 −0.22, Claude Sonnet 4.5 −0.26, Gemini 3 Pro −0.36으로 음수였다. 특정 클러스터 C0와는 0.52~0.57. persona prompt(예: female_45)로 Gemini–C0 상관이 0.39→0.63으로 올랐다. LLM은 사람보다 긴 응답, 어휘 다양성, 슬랭을 더 높게 평가했고, 클러스터 간 취향은 서로 반대일 수도 있다(C0–C6 −0.39). 개인 단위 정합성은 다루지 않았다 — [arXiv 2601.03103](https://arxiv.org/html/2601.03103v1)
- 유머 판정의 LLM-as-judge(New Yorker): 5-shot 프롬프팅으로 "top10 vs #1000" pairwise를 고를 때 GPT-4o 67.3%, Claude 3.5 Sonnet 65.8%, o1 69%. 더 어려운 "30 vs 300"에서는 53~58%로 거의 chance다. crowd 선호 5,580쌍으로 GPT-4o를 SFT하자 82.4% / 63.2%가 됐다. 전문가 5인 평균은 78% / 61.6%, 전문가 간 Fleiss κ는 0.36 / 0.23. persona prompting 이득은 최소(73.5→76.5%) — [arXiv 2502.20356](https://arxiv.org/html/2502.20356)
- Zhang et al. (NeurIPS 2024, 2.2M 캡션, 평점 250M 이상): GPT-4 계열 judge에는 A 위치 쪽으로 쏠리는 강한 position bias가 있어 validation set에서 threshold를 재보정해야 했다. 2개씩 비교하는 pairwise보다 여러 개를 한꺼번에 비교하는 group 방식에서 LLM 판정이 더 정확했다(예: GPT-4-Turbo 77.5%, 전문가 94.3%). 7B reward model의 랭킹 정확도는 약 72~74%. SFT는 오히려 해로웠고 best-of-N과 DPO가 나았다 — [arXiv 2406.10522](https://arxiv.org/html/2406.10522v2)

### Inferences
- 사용자 라벨 100개에서 개인 모델이 넘어야 할 가장 강한 baseline은 "crowd 평균 점수 하나"일 가능성이 크다. Rosenbusch 2023에서 평점 집계만 써도 0.67~0.69가 나왔다. 그러니 1000개 crowd 평점으로 아이템 평균을 먼저 만들고, 개인 모델은 그 위에 residual(사람×아이템)을 얹는 구조가 합리적이다.
- tastemaker가 crowd와 얼마나 비슷한지(개인 라벨과 crowd 평균의 상관)를 먼저 측정해야 한다. 상관이 높으면 crowd 모델만으로 충분하고, 낮으면 개인 head가 필요하다. Oogiri 결과(클러스터 간 상관 음수 가능)를 보면 둘 다 가능하다.
- LLM 규칙 프롬프트의 κ가 음수인 것은 Oogiri에서 LLM과 전체 사용자 상관이 음수였던 결과(LLM이 길고 장황하거나 "있어 보이는" 유머를 선호)와 같은 방향의 현상일 수 있다. Claude가 "pass"로 본 캡션의 길이와 어휘 특성을 tastemaker 라벨과 비교해 보면 바로 진단할 수 있다(추정).
- LLM을 judge로 쓴다면 단건 pass/fail보다 "한 사진의 캡션 N개를 한꺼번에 보여주고 순위를 매기게" 하는 group/listwise 방식이 문헌상 유리하다. 순서를 섞어 여러 번 돌리고 평균 내는 방식으로 position bias를 줄여야 한다.

### Gaps
- 개인 1명 + 라벨 100개 규모에서 annotator-embedding 방식과 단순 개인 LR을 비교한 수치는 찾지 못했다.
- "Who Do Perspectivist Models Predict Well? Annotator Agreement, Sparsity, and Performance"(arXiv 2610.22567)가 바로 이 질문(소수 의견 annotator, sparsity)을 다루는 것으로 보이지만, PDF 본문을 읽지 못해 수치가 없다.
- 한국어 유머의 개인화 연구는 찾지 못했다.

## Q3. 실전 레시피: 임베딩 분류기, CLIP/SigLIP, pairwise reward, contrastive few-shot, self-consistency, 소량 데이터 평가

### Takeaway
10일 / 라벨 100개 조건에서 근거가 가장 탄탄한 조합은 이렇다. (1) crowd 평점으로 아이템 평균 prior를 만든다. (2) 다국어 문장 임베딩(텍스트)과 CLIP 계열 임베딩(사진) 위에 정규화된 logistic regression이나 pairwise Bradley-Terry head를 학습한다. (3) LLM은 judge로 쓰기보다 feature 생성기(설명, 속성 태그)나 listwise 랭커로 쓴다. 평가는 반복 CV와 bootstrap 신뢰구간으로 하고, crowd-mean baseline과 반드시 비교한다.

### Cited Findings
- 문장 임베딩 + LR은 LiteraryTaste에서 개인 선호 0.54(15쌍)→0.63(90쌍)으로 가장 약한 학습 모델이었다. 같은 feature에 작은 MLP를 쓰면 0.64→0.72였다. feature는 semantic(jina-v4)과 style 임베딩이었고, style feature 단독 NN이 0.71로 semantic 단독(0.67)보다 높았다 — [arXiv 2511.09310](https://arxiv.org/html/2511.09310v1)
- LLM이 만든 설명을 입력에 추가하면 판정 정확도가 올랐다(설명 없이 73% → o1-preview 설명 추가 76%). fine-tuned 모델에서도 같은 방향이었다. 이미지 설명 오류(GPT-4o 설명의 약 23.5%)를 고치자 70→73%가 됐다 — [arXiv 2502.20356](https://arxiv.org/html/2502.20356)
- LLM judge의 position bias는 강해서 threshold 재보정이 필요하다. group 비교가 pairwise보다 LLM에게 유리하다 — [arXiv 2406.10522](https://arxiv.org/html/2406.10522v2)
- 개인화 미적 평가(PIAA) 분야에서는 frozen CLIP(ViT-B/16) backbone이 여러 도메인 평균에서 가장 좋았고, 사용자 한 명에게서 샘플을 많이 얻기 어려워 사실상 few-shot 문제로 다뤄진다 — [arXiv 2407.07176](https://arxiv.org/html/2407.07176v1); [CLIP aesthetics arXiv 2307.15640](https://arxiv.org/html/2307.15640v2)
- 사용자별 파라미터를 처음부터 학습하면 sparse feedback에서 과적합한다. 공유 표현 + 저차원 사용자 가중치가 권장된다 — [arXiv 2601.18731](https://arxiv.org/html/2601.18731v1); [LoRe](https://arxiv.org/pdf/2504.14439)
- 같은 사람의 재평가 일관성 자체가 상한을 정한다. 유머 평점 retest r=0.49 — [PMC10624684](https://pmc.ncbi.nlm.nih.gov/articles/PMC10624684/). 이미지 funny/not-funny binary 자기일관성은 84.2±13.3%, pairwise는 91.3% — [HumorDB arXiv 2406.13564](https://arxiv.org/html/2406.13564v2)

### Inferences (구체 레시피, 모두 미검증 제안)
1. **천장부터 측정(0.5일)**: tastemaker에게 이전 라벨 15~20개를 섞어 다시 평가받아 self-agreement를 잰다. 문헌 기준으로는 84% 안팎이 나올 것으로 보이며, 이 값이 예측 정확도의 사실상 상한이다.
2. **baseline 3종**: (a) 다수 클래스, (b) crowd 평균 점수에 threshold를 건 것(1000개 crowd 평점), (c) 현재 Claude 규칙. 개인 모델은 (b)를 이겨야 의미가 있다.
3. **텍스트 feature**: 다국어 임베딩(예: multilingual-e5, bge-m3, jina-v3/v4 중 로컬에서 돌아가는 것)과 저렴한 수작업 feature(길이, 문장 수, 말줄임/물음표, 의성어, 밈 어휘 여부)를 합친다. Oogiri 연구에서 길이와 문장 형식 같은 표면 특성이 클러스터별 취향을 크게 갈랐다는 근거가 있다. LR(L2, C는 nested CV로 고름) 또는 소형 MLP에, crowd 평균을 feature로 같이 넣는다.
4. **pairwise로 데이터 불리기**: 같은 사진 안에서 pass 캡션과 fail 캡션을 쌍으로 만들면 100개 pointwise 라벨이 수백 쌍이 된다. 여기에 Bradley-Terry head(−log σ(s_pass − s_fail))를 학습하면 "같은 사진 안 리랭킹"이라는 실제 용도와 맞는다.
5. **LLM 사용법 바꾸기**: 규칙을 주고 pass/fail을 묻지 말고, (a) 사진별 캡션 N개를 listwise로 순위 매기게 하고 순서를 섞어 3~5회 self-consistency 평균을 낸다. (b) tastemaker의 pass/fail 쌍을 contrastive few-shot("이건 통과, 이건 탈락. 차이는?")으로 넣고, 그 차이 설명을 다시 규칙으로 요약시킨다. (c) LLM 점수는 feature 하나로만 LR에 넣는다. LiteraryTaste 기준으로 few-shot LLM 단독은 55~62% 수준이므로 단독 판정기로는 기대치를 낮춰야 한다.
6. **평가**: n=100이면 정확도의 95% CI가 대략 ±10%p, n=50의 κ CI는 대략 ±0.25~0.3이다(이항 SE로 낸 근사, 내 계산). 그러니 5-fold × 20회 반복 stratified CV(또는 LOO)로 정확도, κ, AUC를 내고 bootstrap CI를 같이 보고한다. 하이퍼파라미터는 nested CV 안에서만 고르고, 같은 사진의 캡션은 같은 fold에 넣는다(GroupKFold, 사진 단위 누수 방지). 리랭킹 목적이라면 "사진별 top-1이 pass일 확률(precision@1)"을 핵심 지표로 쓴다.
7. **Active labeling**: 남은 라벨 예산은 모델이 가장 불확실한 캡션(p≈0.5)이나 crowd와 개인 예측이 갈리는 항목에 쓰는 것이 효율적이다(PIAA 쪽 "preference-rich sample mining" 아이디어와 같은 방향 — [arXiv 2607.15752](https://arxiv.org/pdf/2607.15752), 본문 미확인).

### Gaps
- 한국어 짧은 유머 캡션에서 어떤 다국어 임베딩이 가장 나은지 비교한 결과는 찾지 못했다.
- 라벨 10/50/100장 수준에서 PIAA의 정확한 few-shot 수치는 확인하지 못했다(검색에서 표 수치가 나오지 않음).
- contrastive few-shot이나 self-consistency가 "개인" 취향 예측에서 효과가 있다는 정량 근거는 찾지 못했다. 위 제안은 일반 LLM-judge 문헌에서 외삽한 것이다.

## Q4. 사진의 "유머 잠재력"/funniness 예측 (HumorDB 2024, 시각적 incongruity 등)

### Takeaway
이미지 funny/not-funny 이진 분류에서 VLM과 대형 vision backbone은 실사 사진 기준 약 72~79%를 낸다. 하지만 funniness 점수 회귀에서 zero-shot VLM(GPT-4o)은 분포 기반 chance보다도 나빴다. 사람의 자기일관성도 약 84% 수준이다. "이 사진에 웃긴 캡션을 붙일 여지가 있는가(caption potential)"를 직접 다룬 데이터셋은 찾지 못했다. 그러니 사진 쪽은 CLIP/SigLIP 임베딩에 개인/crowd 라벨로 linear probe를 학습하는 것이 가장 현실적이다.

### Cited Findings
- HumorDB(Kreiman Lab, 2024, ICCV 2025 포스터): 최소한의 편집으로 funny↔not-funny가 뒤바뀌는 이미지 쌍으로 구성된다(논문 1,271쌍, README는 1,771/1,771로 수치가 서로 다름). 과제는 binary, 1~10 rating, pairwise "어느 쪽이 더 웃긴가" 세 가지. CC BY 4.0, HF `kreimanlab/HumorDB` — [arXiv 2406.13564](https://arxiv.org/abs/2406.13564); [GitHub](https://github.com/kreimanlab/HumorDB)
- Binary 정확도(실사 Photos 범주): GPT-4o zero-shot 75%, Gemini-Flash 73%, LLaVA fine-tuned 79%, ViTG-14 72%, ViT-Huge 64%. 스케치 범주는 모든 모델이 약 50%(chance) — [arXiv 2406.13564v2](https://arxiv.org/html/2406.13564v2)
- Rating 회귀 RMSE(낮을수록 좋음): LLaVA FT 1.68, ViTG-14(학습) 1.76, Gemini-Flash zero-shot 2.06, GPT-4o zero-shot 2.61, 사람 2.72, 분포 기반 chance 2.69. 학습한 vision backbone은 chance를 이겼고, GPT-4o zero-shot은 chance 수준이었다 — [arXiv 2406.13564v2](https://arxiv.org/html/2406.13564v2)
- 사람 일관성: binary 자기일관성 84.2±13.3%, pairwise 91.3±14.8%, rating test–retest ρ=0.89. 실험실 대 온라인 상관은 binary ρ=0.78, rating ρ=0.72 — [arXiv 2406.13564v2](https://arxiv.org/html/2406.13564v2)
- 이미지가 judge에게 별 도움이 되지 않는 경우도 있다. New Yorker 캡션 판정에서 GPT-4-Turbo-vision에 빈 이미지를 줬을 때(61.5%)와 실제 만화를 줬을 때(60.5%)의 정확도가 비슷했다 — [arXiv 2406.10522](https://arxiv.org/html/2406.10522v2)
- 이미지-캡션 유머 데이터: BoketeDB(이미지 70,981장, 캡션 999,571개), Oogiri-GO(CVPR 2024, 13만 개 이상, 영/중/일), HF `YANS-official/ogiri-bokete`(점수 포함). 다만 upvote는 "그 자체로 웃김"과 같지 않다는 비판이 있다 — [Neural Joking Machine arXiv 1805.11850](https://ar5iv.labs.arxiv.org/html/1805.11850); [Oogiri-GO arXiv 2312.02439](https://arxiv.org/html/2312.02439v3); [Oogiri-Master arXiv 2512.21494](https://arxiv.org/html/2512.21494v1); [HF ogiri-bokete](https://huggingface.co/datasets/YANS-official/ogiri-bokete)
- 개인화 미적 평가에서 frozen CLIP ViT-B/16이 강한 backbone이고, 보지 못한 사용자로의 zero-shot 일반화는 약하다 — [arXiv 2407.07176](https://arxiv.org/html/2407.07176v1)

### Inferences
- 현재 사진 κ≈0.12(53장)는 HumorDB 수치와 크게 어긋나지 않는다. HumorDB는 "사진 자체가 웃긴가"를 묻는 반면, 이 프로젝트는 "캡션을 붙이면 웃길 여지가 있는가"를 묻는다. 두 개념은 다르다(예: 평범하지만 표정이 애매한 사진이 caption potential은 더 높을 수 있다). 그러니 HumorDB로 학습한 모델을 그대로 가져다 쓰기보다는 CLIP/SigLIP 임베딩에 개인 라벨 53~100장 + crowd 평점으로 logistic/ridge probe를 학습하고, GroupKFold CV로 평가하는 편이 맞다(추정).
- 보조 신호로 Bokete/Oogiri-GO에서 "이미지별 캡션 투표 최댓값/분산"을 caption-potential 프록시로 삼아 CLIP probe를 사전학습한 뒤 개인 라벨로 미세조정하는 방법을 생각해 볼 수 있다. 일본어 데이터의 도메인 차이가 있고 효과는 검증되지 않았다.
- VLM은 판정자보다는 "사진 속 incongruity 요소(표정, 자세, 상황 불일치)"를 태깅하는 feature 추출기로 쓰고, 그 태그를 probe의 추가 feature로 넣는 방식이 HumorDB의 "VLM은 설명은 잘하지만(4.1/5) 점수는 못 맞힌다"는 결과와 맞는다.

### Gaps
- "caption potential"(캡션을 붙였을 때 웃겨질 잠재력)을 직접 라벨링한 공개 데이터셋이나 연구는 찾지 못했다.
- HumorDB의 pairwise 정확도와 CLIP linear probe 수치는 본문 표에 없어(그림에만 있음) 인용하지 못했다.
- SigLIP과 CLIP을 유머/미적 판단에서 직접 비교한 수치는 확인하지 못했다.
- 시각적 incongruity 이론 기반 예측 연구(구체 수치)는 이번 조사 범위에서 찾지 못했다.
