# 인용 검증 결과 (2026-11-29)

조사 에이전트가 쓴 문서 6개(`research/related_work.md`, `research/reading_list.md`, `research/humor_theory.md`, `reports/짤 제목 유머 개선안.md`, `reports/재미란 무엇인가.md`, `process/insights.md`)의 논문 인용(제목, 저자, 학회, 연도, 링크)과 논문에 붙인 숫자를 원문(arXiv, ACL Anthology, AAAI, 출판사, PMC/KCI)과 대조했습니다. 뉴스·블로그·위키·대학 행정 문서는 대부분 검증 대상에서 뺐습니다. 프로젝트 파일은 고치지 않았습니다.

## 요약

- 검증한 인용: 174건 (같은 논문이 여러 문서에 나오면 문서별로 따로 셌습니다)
- 일부 틀림: 36건, 찾을 수 없음(지어낸 논문): 0건, 확인됨: 138건
- 2025~2026년 논문(K-Humor, Oogiri AAAI-26, Jokeasy, Zou & Xu, Shaib 2025, lmfaoooo, KoNeoBench, Multilingual Hivemind 등)은 모두 실제로 있습니다
- 요청받은 핵심 숫자 LiteraryTaste 55%/69%/76%, Rosenbusch 약 35%(34.84%), NYCC 54.4% 대 1.6%, Kiritchenko 2017(0.98 대 0.95, 약 30%), K-Humor 0.65/0.44/α=0.124는 원문 숫자와 같습니다. "비교 약 200건"은 논문 값이 아니라 직접 계산한 값이고, 다시 계산하면 약 194건이라 맞습니다
- 틀린 것은 대부분 숫자 자체가 아니라 **숫자를 무엇의 값으로 소개했느냐**입니다 (판정자가 LLM인지 사람인지, 어느 연구·어느 표의 값인지)

## 먼저 고칠 것

1. `reports/짤 제목 유머 개선안.md`, Greszki 2014 speeder 기준: "중앙값의 30~50% 미만"은 틀렸습니다. 원문은 "중앙값보다 30·40·50% 빠름", 즉 중앙값의 70·60·50% 미만입니다. 잠금 부록에 들어갈 규칙이라 가장 먼저 고쳐야 합니다
2. `reports/재미란 무엇인가.md`, Andersen et al. 2023: 링크(PMC10656941)가 다른 논문(Kiverstein & Miller 2023)입니다. DOI 10.1037/rev0000369로 바꿉니다
3. `research/humor_theory.md`, Zhang 2024의 "Claude-3-Opus 54.4%, GPT-4o 44.5%": GPT-4 판정 값입니다. 사람 전문가 기준으로는 1.6%라고 같이 적어야 합니다. "PPO는 실제 웃김 그대로"도 틀려서, 실제 승률이 24.73%에서 4.95%로 떨어졌습니다
4. `reports/재미란 무엇인가.md`, arXiv 2510.13939의 "82.7% → 62%": v4 원문에 이 숫자가 없습니다. 원문의 오즈비로 바꿉니다
5. `process/insights.md` #21과 `research/reading_list.md`: 우리 46%(통과/탈락 일치율)와 LiteraryTaste 55%(쌍대 선택, 우연 50%)는 직접 비교할 수 없습니다. 두 문서가 "아래쪽"과 "같은 범위"로 서로 다르게 쓴 것도 하나로 맞춰야 합니다
6. `process/insights.md` #26: Rosenbusch의 "7~17%, 23~39%"(연구 1~4)와 "약 35%"(연구 5)는 서로 다른 연구의 값입니다. 섞어 쓰지 않습니다
7. `reports/짤 제목 유머 개선안.md`: HumorDB 72~79%(일부 모델만), 2502.20356 73→76%(이미지 설명이 아니라 o1 유머 설명), Hossain α(예비 단계 값이고 전체는 0.20), KoNeoBench(오용이 아니라 이해)의 설명을 바로잡습니다
8. 이미 확인된 표시는 풀어도 됩니다: Zhang NeurIPS 2024 D&B, Sakabe AAAI-26(40권 pp. 32867–32874), Inside Jokes 64~69%, CHI 2027 포스터 마감 2027-01-21, Multilingual Hivemind, Goree AAAI 2023

## 문제 있는 인용

| 문서 | 인용 | 판정 | 원문 링크 | 고칠 내용 |
|---|---|---|---|---|
| reading_list.md | 카드 6 Zhang et al. Humor in AI (NYCC): 학회 표기 [미확인], "DPO가 가장 나았다", 군중 35.4% | 일부 틀림 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/e297fb6cd1690ee5b39c5bb4c58ad801-Abstract.html , https://arxiv.org/html/2406.10522v2 | 학회는 NeurIPS 2024 Datasets & Benchmarks로 확인되므로 [미확인]을 지운다 (NeurIPS 37, pp. 125264–125286). "DPO가 가장 나았다"는 "미세조정 방법(Mistral) 가운데 DPO가 Best Pick 승률에서 가장 나았지만 GPT-4o·Claude 0-shot에는 못 미쳤다"로 좁힌다. 군중 35.4%는 표 4 값이고 본문에는 34%로 적혀 있다는 점을 덧붙인다. 54.4%(GPT-4 Turbo 판정), 1.6%(전문가 1인), 284,183,913건, 365회, 6,044개, 821/85표, 1.214/1.824, 17.03%→4.95%(표 9), 묶음 비교가 쌍대비교보다 정확, SFT 악화는 모두 원문과 같다 |
| reading_list.md | 카드 10 Sakabe et al. Oogiri: 학회 AAAI-26 [미확인] | 일부 틀림 | https://ojs.aaai.org/index.php/AAAI/article/view/40567 | AAAI-26 게재가 AAAI 프로시딩(40권, pp. 32867–32874)에서 확인되므로 [미확인]을 지운다. 표 1 수치(2.563/1.913/1.232, Gemini 1.803, GPT-4.1 1.621, Claude 1.504), Spearman(GPT-4.1 0.224, Gemini 0.169, Claude 0.266), 공감/참신성, 주석자 4명, 0~4점은 원문과 같다. 초록에는 "5-point"로 적혀 있어 원문 자체가 0~4점과 어긋난다 |
| reading_list.md | 카드 3 Kim & Chilton HumorSkills: 제목과 arXiv 표기 | 일부 틀림 | https://arxiv.org/abs/2502.07981 , https://computationalcreativity.net/iccc26/papers/ICCC26_paper_82.pdf | 카드 제목은 ICCC 2026판 제목과 같다. arXiv 2502.07981(v1)은 제목이 "AI Humor Generation: Cognitive, Social and Creative Skills for Effective Humor"로 다르고 학회 표기가 없으니 두 제목을 구분해 적는다. 수치(32명, 6,015건, 2.27, −0.213 p<0.0001, Instagram 대비 0.078 p=0.053, Flickr 30장·21명·0.291, 미세조정 80개, 30개→5개)는 원문과 같다. p=0.022 대 표 2 p=0.000 불일치는 대상 외 이미지(카메라롤) 연구의 것이라고 명시한다 |
| research/humor_theory.md | Zhang et al. (NeurIPS 2024): "상위 10개 사람 캡션 대비 승률 Claude-3-Opus 54.4%, GPT-4o 44.5%" | 일부 틀림 | https://arxiv.org/html/2406.10522v2 (표 3·4) | 숫자는 맞지만 GPT-4(Turbo) **판정자 기준**의 Overall 승률이다. 사람 평가에서는 전문가 1.6%, 군중 35.4%(본문은 34%)만 Claude를 상위 10개보다 선호했다. "LLM 판정 기준"이라고 밝히고 사람 평가 수치를 나란히 적어야 한다. GPT-4o는 사람 평가 대상이 아니었다. 중앙값 대비 88.46%/86.81%는 맞다 |
| research/humor_theory.md | Zhang et al.: "PPO는 보상만 올리고 실제 웃김은 그대로 (reward hacking). DPO가 가장 유망" | 일부 틀림 | https://arxiv.org/html/2406.10522v2 (5.1절, 표 9) | PPO에서는 보상이 0.0057에서 0.2587로 오르는 동안 중앙값 대비 승률이 24.73에서 4.95로 **떨어졌다**("그대로"가 아니다). 논문은 "reward hacking"이라는 말을 쓰지 않는다(분포 밖 생성으로 추정). DPO는 Best Pick에서 유의하게 올랐고 다양성도 좋았지만, 논문이 "가장 유망"이라고 쓰지는 않았다. "DPO만 유의한 개선을 보였다" 정도로 고친다. SFT 악화와 BoN 다양성 감소는 맞다 |
| research/related_work.md | MemeQA (2025) ACL: "밈 이해를 시각·상식·문화 지식으로 분리" | 일부 틀림 | https://aclanthology.org/2025.acl-long.927 | 초록은 밈 이해에 시각 인식·상식 추론·문화 지식이 "필요하다"고 말할 뿐이고, 실제 평가는 "7개 인지 측면"으로 나눈다. "7개 인지 측면으로 평가"로 고치고 저자(Nguyen et al., ACL 2025, pp. 18926–18946)를 넣는다 |
| process/insights.md | #26 Rosenbusch 2022: "농담 자체 7~17%, 평가자 23~39%, 평가자×농담 약 35%" | 일부 틀림 | https://doi.org/10.1177/09567976221098595 (표 2, 연구 5) | 7~17%와 23~39%는 상호작용을 잴 수 없었던 연구 1~4(표 2)의 값이고, 34.84%는 연구 5의 값이다. 연구 5 자체는 평가자 20.05%, 자극 13.07%, 상호작용 34.84%였다. 서로 다른 연구의 숫자를 한 분해처럼 나열하지 말고 "연구 1~4: …, 연구 5: 평가자 20%, 자극 13%, 상호작용 35%"로 나눈다. #20의 "약 35%"는 맞다 |
| process/insights.md | #21 LiteraryTaste: "few-shot 약 55%, 판정 15개로 학습한 작은 모델 약 69%, 90개면 약 76%. 우리 46%는 … 이 범위 아래쪽" | 일부 틀림 (비교 방식) | https://arxiv.org/html/2511.09310v1 (그림 4·5) | 숫자는 맞다: o4-mini few-shot 약 0.55~0.56, 미세조정 ModernBERT-large 15개 약 0.69, 90개 약 0.76. 하지만 LiteraryTaste는 우연 수준이 50%인 쌍대 선택이고, 우리 46%는 통과/탈락 일치율이라 우연 수준이 다르다. 직접 비교하면 안 되고 κ로 비교해야 한다. "작은 모델"은 ModernBERT-large(약 4억 파라미터) 미세조정이라고 밝힌다. 또 reading_list.md는 46%를 few-shot과 "같은 범위"라고 하고 여기서는 "아래쪽"이라 해서 서로 맞지 않으니 하나로 정한다 |
| 개선안 | Greszki, Meyer, Schoen (2014) speeder 기준 "문항 응답시간이 중앙값의 30~50% 미만" (표 3번) | 일부 틀림 | https://www.sowi.uni-mannheim.de/media/Lehrstuehle/sowi/Schoen/PDFs/Greszki_Meyer_Schoen_2014_Impact_of_Speeding.pdf | 원문 기준은 "중앙값보다 30%·40%·50% 이상 빠름", 즉 응답시간이 중앙값의 70%·60%·50% 미만입니다. "중앙값의 30~50% 미만"은 훨씬 느슨한(거의 안 걸리는) 기준이라 뜻이 바뀝니다. 잠금 부록에 넣기 전에 고쳐야 합니다 |
| 개선안 | HumorDB: "실사 사진 이진 분류는 VLM과 대형 vision backbone이 72~79%" | 일부 틀림 | https://arxiv.org/html/2406.13564v2 | 표 6(Photos)에서 vision backbone은 대부분 56~64%(ViT-Huge 64%, DINOv2 59%)입니다. 72~79%는 미세조정 LLaVA(79%), GPT-4o(75%), Gemini-Flash(73%), ViTG-14(72%) 등 일부 모델만입니다. 84.2±13.3%, 91.3%(반복 비교 자기일관성), RMSE 2.61 대 2.69는 맞습니다. 학회는 ICCV 2025 |
| 개선안 | arXiv 2502.20356 (Zhou et al. 2025): "이미지 설명 같은 LLM 생성 feature를 더하면 73%→76%" | 일부 틀림 | https://arxiv.org/html/2502.20356 | 73%→76%는 이미지 설명이 아니라 o1-preview가 만든 유머 설명(explanation)을 넣었을 때입니다(GPT-4o 설명은 71%). 이미지 설명 개선은 70%→73%입니다. 대표 수치는 67%→82.4%(군중 선호로 미세조정) |
| 개선안 | Who Laughs with Whom? (arXiv 2601.03103): "전체 사용자 점수와 LLM 판정의 상관 Claude Sonnet 4.5 −0.26, GPT-5.1 −0.22, Gemini 3 Pro −0.36" | 일부 틀림 | https://arxiv.org/html/2601.03103v1 | 숫자와 57,751표(276명)는 맞지만, 상관 대상은 "점수"가 아니라 전체 사용자와 각 LLM에서 추정한 BTL 선호 요인 가중치 사이의 Pearson 상관입니다. 저자는 "약한 음의 상관"이라고 씁니다. "LLM이 긴 응답·어휘 다양성·슬랭을 높게 평가"는 사용자 군집과 비교한 결과입니다 |
| 개선안 | Hossain et al. (2019) + Castro et al. (2018): "선별·훈련된 평가자의 유머 평정 일치도 Krippendorff α 0.57~0.64" | 일부 틀림 | https://arxiv.org/pdf/1906.00274 ; https://arxiv.org/abs/1710.00477 | Hossain의 0.57(내부 심사자)·0.64(자격 통과 터커)는 자격 심사용 소표본 값입니다. 실제 데이터셋 전체의 심사자 일치도는 α=0.20입니다. Castro는 α=0.5710 하나만 보고하고 평가자를 선별·훈련했다는 말은 없습니다(인터넷 자원 평가자). "본 데이터에서는 0.2 수준"으로 고치는 것이 맞습니다. Hossain은 NAACL 2019 |
| 개선안 | Who Annotates in NLP? (arXiv 2606.02255): "ACL 논문들이 자주 누락한다고 지적된 평가자 수·모집 경로·보상·일치도" | 일부 틀림 | https://arxiv.org/abs/2606.02255 | 초록에 따르면 모집 방법과 주석량은 자주 보고되고, 자주 빠지는 것은 훈련, 언어 능력, 보상, 인구통계, 판정 조정, 일치도 값입니다. "평가자 수·모집 경로"는 누락 목록에서 빼야 합니다. 제목: Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting between 2018 and 2025 (Kunilovskaya et al.) |
| 개선안 | KoNeoBench (arXiv 2609.19916): "한국어 신조어 오용을 다루는 벤치마크" | 일부 틀림 | https://arxiv.org/abs/2609.19916 | 오용이 아니라 신조어 이해(구성 요소 복원, 의미 범주 구분, 정의 생성)를 평가하는 벤치마크입니다(신조어 1,785개, Lee et al., 2026-09). "신조어 이해 벤치마크"로 고칩니다 |
| 개선안 | arXiv 2407.07176: "개인화 미적 평가에서 frozen CLIP ViT-B/16이 강한 backbone" | 일부 틀림 | https://arxiv.org/html/2407.07176v1 | 논문(Yun & Choo, Scaling Up Personalized Image Aesthetic Assessment via Task Vector Customization)은 OpenCLIP ViT-B/16·ViT-L/14를 데이터베이스별로 미세조정해 task vector를 만들고, 개인화 단계에서만 계수 외 파라미터를 고정합니다. "frozen CLIP 위 선형 probe가 강하다"는 직접 근거가 아니며, ViT-B/16은 "작은 모델에서도 좋은 결과" 정도로만 언급됩니다 |
| 개선안 | Persona Effect (Hu & Collier, arXiv 2402.10811): "페르소나 프롬프트의 이득도 평균 약 1%" | 일부 틀림 | https://arxiv.org/html/2402.10811 | "평균 1%"는 EPIC 데이터셋 한 곳의 값입니다. 전체 요약은 "작지만 유의한 개선"이고, 페르소나 변수는 주석 분산의 10% 미만을 설명합니다. 모델·데이터에 따라 R²가 최대 0.23 오르기도 합니다. "EPIC 기준 약 1%"로 범위를 밝힙니다 |
| 개선안 | Looyestyn et al. (2017) PLOS ONE: "데이터 품질을 다룬 연구는 2편뿐이고 결과도 엇갈림" | 일부 틀림 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5376078 | 15편 중 12편 긍정, 이질성 때문에 메타분석을 하지 않음, 한 번에 끝나는 과제에서 효과가 뚜렷함은 맞습니다. 그런데 정확도·정답 수를 결과로 잰 연구는 4편(3편 긍정, 1편 무효과)으로 읽히고 "2편"은 확인하지 못했습니다. 원문 표를 다시 보고 숫자를 고치거나 빼야 합니다 |
| 개선안 | 위픽레터 W컨셉 사례: "모든 단계 이탈률이 3% 미만" | 일부 틀림 | https://letter.wepick.kr/post/24527 | 첫 단계(테스트 시작) 이탈률은 3.29%로 3%를 넘습니다(기사 요약 문장 자체가 부정확). 177,390회, 9,793/859/639회, 클릭 12,918 대 플레이 18,096, 여성 77.02%는 맞습니다 |
| 개선안 | Oliveira et al. (2017) "개인화 피드백이 입소문 모집 도구 역할" [미검증] | 일부 틀림 | https://www.eecs.harvard.edu/~kgajos/papers/2017/oliveira17labinthewild.shtml | 논문(CSCW '17 Companion, 설계 지침)은 있지만 초록에는 입소문 모집 주장이 없습니다. 개인화 피드백을 참가자 혜택·설계 요소로만 다룹니다. 근거로 쓰지 말고 빼거나, Li, Gajos, Reinecke 2018로 대체합니다 |
| 개선안 | Tanczos, Nowak, Mankoff (2017) "KL-LUCB의 절감 효과는 합성 시뮬레이션에서만 보고" | 일부 틀림 | https://arxiv.org/abs/1709.03570 | 실험은 합성 데이터와 실제 New Yorker 공모전 2회(558, 512) 응답의 부트스트랩입니다. 수치(20~30% 절감)는 합성에서만 나오고, 실제 데이터에서는 비율 없이 "512회에서 뚜렷한 개선"이라고만 씁니다. 비교 대상도 균등 배분이 아니라 sub-Gaussian 계열 bound입니다. "절감 수치는 합성 시뮬레이션에서만, 실제 데이터는 부트스트랩 재표집"으로 고칩니다. arXiv 프리프린트 |
| 개선안 | Zhang et al. (2024) NYCC: "RLHF... / best-of-N" 외 "PPO 17.03%→4.95%"(reading_list에도 있음), "DPO가 가장 나음" | 일부 틀림 | https://arxiv.org/html/2406.10522v2 | (이 문서에는 해당 문장이 직접 없지만 같은 출처) PPO는 17.03%→24.73%(10회차)→4.95%(50회차)로 정점이 있습니다. DPO는 Best-Pick에서만 가장 낫고, 전체 승률은 BoN이 더 높습니다. 개선안에 적힌 "후보 50개 best-of-N이 다양성을 낮춤"은 맞습니다(50개 중 상위 10개, EAD·SBERT 최저) |
| 개선안 | Rosenbusch & Visser (2023) Sci Rep: binary 정확도 0.70~0.76, 과거 평점·crowd 평균이 핵심, 인구통계·Big Five 거의 무기여, 재검사 r=0.49 | 일부 틀림 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10624684/ | 정확도 범위는 예측 변수 조합에 따라 0.64~0.76이고, 0.705(연구 1)·0.760(연구 2)은 최고 모델 값입니다. "최고 모델 0.70~0.76"으로 고칩니다. 나머지는 맞습니다 |
| 재미란 무엇인가.md | Andersen et al.(2023, *Psychological Review*) 놀이 = 예측오차를 기대보다 빠르게 줄이기, 링크 PMC10656941 | 일부 틀림 | https://doi.org/10.1037/rev0000369 | 링크가 다른 논문입니다. PMC10656941은 Kiverstein & Miller(2023) "Playfulness and the meaningful life", *Neuroscience of Consciousness*입니다. Andersen, Kiverstein, Miller, Roepstorff(2023) "Play in predictive minds: A cognitive theory of play", *Psychological Review* 130(2), 462–479로 링크를 바꿔야 합니다. 내용 요약은 Andersen 논문과 맞습니다 |
| 재미란 무엇인가.md | Chakrabarty et al.(arXiv 2510.13939) 작가 전작으로 파인튜닝하자 전문가 선호가 사람 글 82.7%에서 AI 글 62%로 뒤집힘 | 일부 틀림 | https://arxiv.org/abs/2510.13939 | 82.7%와 62%는 v4 초록이나 본문(앞부분)에서 찾을 수 없습니다. v4는 오즈비로 보고합니다. MFA 독자 기준으로 프롬프트 조건에서 문체 충실도 OR=0.16(사람 선호), 파인튜닝 뒤 충실도 OR=8.16, 품질 OR=1.87(AI 선호)입니다. 62%는 일반 독자가 프롬프트 조건에서 AI를 고른 비율(50–62%)입니다. 숫자를 OR로 바꾸고, 제목("Readers Prefer Outputs of AI Trained on Copyrighted Books over Expert Human Writers", Chakrabarty, Ginsburg, Dhillon)과 동료심사 전 프리프린트라는 점을 적어야 합니다 |
| 재미란 무엇인가.md | 김윤경 2017(KCI ART002210547)을 '구조 만들기→급소 찌르기' 2단 구조의 근거로 인용 | 일부 틀림 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002210547 | 김윤경(2017, 국어교육학연구 52(1))은 아재 개그 연구이고, 담화 구조를 '생산-재생산 / 생산-모방'으로 나눕니다. '구조 만들기/급소 찌르기'라는 표현은 조국현(2015, 텍스트언어학 39)에만 나옵니다. "반복해 확인한"을 빼고 조국현 2015만 근거로 남겨야 합니다. 같은 링크를 뒤에서 아재개그 근거로 쓴 부분은 맞습니다 |
| 재미란 무엇인가.md | 한국 참가자가 HSQ 네 하위척도 모두 미국 참가자보다 낮았다 (Behav. Sci. 2025) | 일부 틀림 | https://www.mdpi.com/2076-328X/15/3/252 | 논문은 Berrios, Hu, Vaid(2025) "Choosing One's Words: Conversational Indirectness and Humor Style in Two Distinct Cultural Groups"입니다. 초록 기준으로 영어 L1 집단(56명)이 한국어 L1 집단(미국 유학생 32명)보다 높았던 것은 친화적·자기고양적 유머 두 척도이고, 자기패배적·공격적 유머는 두 집단 모두 낮았습니다. "네 하위척도 모두"를 "친화적·자기고양적 유머에서 낮았다"로 바꾸고, 표본이 미국 내 한국인 유학생 32명이라는 점을 적어야 합니다 |
| 재미란 무엇인가.md | 짤방 이미지 16,282장으로 유머를 탐지한 학회 발표 (KIPS ACK 2025) | 일부 틀림 | https://di0zxmb8pwajl.cloudfront.net/kips/conference/ack2025/abs/KIPS_C2025B0014F.pdf | 유머 탐지가 아니라 부정적(유해) 한국어 밈 탐지입니다(성아영, 박은일, "A Computer Vision-Based Approach for Detecting Negative Korean Memes"). 16,282장은 수집한 이미지 수이고, 라벨을 붙인 것은 10,590장입니다. 문장을 고쳐야 합니다 |
| 재미란 무엇인가.md | 다국가 대규모 연구는 흥미를 대처 가능성과 목표 관련성으로 가장 잘 설명 (Dukes et al. 2024) | 일부 틀림 | https://doi.org/10.1038/s41598-024-70751-6 | 논문은 Dukes, Audrin, Clément, Mortillaro(2024) "Comparing competing characterizations suggests there might be more than one type of interest", *Scientific Reports*입니다. 연구 4개, 총 993명이고, 다국가 연구라는 근거는 찾지 못했습니다. 결론은 "단순 자극에는 2평가 모델이 맞고 실제 흥미에는 더 복잡한 모델이 맞으며, 흥미가 한 종류가 아닐 수 있다"입니다. "다국가 대규모", "대처 가능성과 목표 관련성으로 가장 잘 설명"은 원문으로 다시 확인하거나 고쳐야 합니다. 본문의 링크(unige.ch PDF)는 지금 404입니다 |
| 재미란 무엇인가.md | Berlyne 전통의 interestingness-복잡성 정적 상관, pleasingness 부적 상관 (Marin et al. 2016을 출처로) | 일부 틀림 | https://www.frontiersin.org/articles/10.3389/fnhum.2016.00536/full | Marin et al.(2016) 본문에는 interestingness 결과가 없습니다(복잡성과 pleasingness의 부적 상관, Wundt 역U가 늘 재현되지는 않는다는 내용만 있습니다). "흥미와 즐거움의 예측변수가 다르다"는 Berlyne(1971)의 결과는 Silvia & Kashdan(2009)이 설명합니다. 출처를 Silvia & Kashdan 2009(또는 Berlyne 원전)로 바꿔야 합니다 |
| 재미란 무엇인가.md | Doshi & Hauser 2024 "유사도 10.7% 증가" (UCL 보도자료 기준 [미검증]) | 일부 틀림 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532 | 10.7%는 원문에 있지만 "증가율"이 아닙니다. 사람만 쓴 이야기들의 유사도 범위(8.10점) 대비 AI 아이디어 1개 조건의 증가분(b=0.871)이 차지하는 비율이 10.7%이고, 5개 조건은 8.9%입니다. UCL 보도자료의 10.7%는 다른 수치(창의성이 낮은 작가의 새로움 향상)입니다. 원문 기준으로 "유사도 범위의 10.7%만큼 증가"로 고치고 [미검증]을 떼면 됩니다 |
| 재미란 무엇인가.md | 한민·한성열(2007) 신명이 '통제된 무질서'로 부정 정서를 해소 | 일부 틀림 | https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART001064442 | 초록의 표현은 '약속된 무질서'입니다. 나머지(자기가치감 회복, 강렬함, 집단 전이)는 맞습니다. 한국심리학회지: 일반 26(1), 83–103 |
| 재미란 무엇인가.md | 비대면수업 재미 척도, 대학생 249명 요인분석으로 3요인 33문항 | 일부 틀림 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002953441 | 249명은 예비조사 표본이고, 본조사는 대학생 450명입니다. 3요인 33문항은 맞습니다(양황규, 박성미 2023, 수산해양교육연구 35(2)) |
| 재미란 무엇인가.md | 몰입 구성요소를 몰두, 도전-기술 균형, 즐거움의 세 메타요인으로 통합하자는 제안 (PMC9022035) | 일부 틀림 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9022035 | 링크는 Peifer et al.(2022) "A Scoping Review of Flow Research"입니다. 세 메타요인 통합은 이 리뷰가 Engeser(2021)의 제안으로 소개한 것이고, 리뷰 자신의 제안이 아닙니다. "Engeser(2021, Peifer et al. 2022에서 재인용)"로 고쳐야 합니다 |
| 재미란 무엇인가.md | 박인성(2022) '내수용 드립'이 늘며 밈이 부족주의적으로 파편화 | 일부 틀림 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002850503 | 논문(대중서사연구 28(2), 2022)은 있고, 밈이 구분짓기와 소속감의 표지로 쓰인다는 부족주의 논의도 맞습니다. 다만 초록에는 '내수용 드립'이라는 말이 없고, 남초 커뮤니티(디시인사이드)가 대상입니다. 본문에서 확인하기 전에는 작은따옴표 인용을 빼야 합니다 |
| 재미란 무엇인가.md | Northeastern Khoury 기사: 전문가들도 AI slop 표시 일치도가 낮음, α 0.34~0.45 [미검증] | 일부 틀림 | https://arxiv.org/html/2509.19163v1 | 수치는 Khoury 기사가 아니라 Shaib et al. 논문에 있습니다. Krippendorff α(MASI) 0.34(정보 효용, 문체 품질)와 0.45(정보 품질)는 주제 단위 일치도입니다. 이진 "slop" 판정은 Cohen κ −0.15~0.29로 더 낮습니다. 출처를 논문으로 바꾸고 [미검증]을 떼면 됩니다 |

## 확인된 인용

| 문서 | 인용 | 판정 | 원문 링크 | 고칠 내용 |
|---|---|---|---|---|
| reading_list.md | 카드 12 Verbalized Sampling: ICML 2026 (PMLR 306) | 확인됨 | https://proceedings.mlr.press/v306/zhang26hy.html , https://arxiv.org/html/2510.01171v3 | 없음. α̂=0.57±0.07(Llama 3.1 405B Base), 1.6~2.1배, 30명, 1~4점, 농담 Direct 1.83 / Sequence 2.93 / VS 3.01, 일치도 0.86 확인. 저자는 Jiayi Zhang, Simon Yu, Derek Chong, Anthony Sicilia, Michael R. Tomz, Christopher D. Manning, Weiyan Shi |
| reading_list.md | 카드 11 Artificial Hivemind: NeurIPS 2025 D&B, 구두, Best Paper | 확인됨 | https://arxiv.org/abs/2510.22954 , https://blog.neurips.cc/2025/11/26/announcing-the-neurips-2025-best-paper-awards/ | 없음. 저자 10명(Yejin Choi 포함), Infinity-Chat 26,070개, 100×50, top-p 0.9/temp 1.0, 79%, min-p+temp 2.0에서 61.2%, 모델 간 0.71~0.82(DeepSeek-V3–GPT-4o 0.81), 31,250건·항목당 25명 확인 |
| reading_list.md | 카드 1 Rosenbusch, Evans, Zeelenberg (2022) Psychological Science 33(9) 1386–1394 | 확인됨 | https://doi.org/10.1177/09567976221098595 | 없음. 사전등록 연구 5개, 자극 4,997/140/40/120, Jester 평정 1,842,370건, 부트스트랩 500회, 평가자 23.15~38.75%·자극 7.09~16.55%(표 2), Jester 33.68%/7.09%, 연구 5의 811명·555명·85,785건·35개·7점·3주, 20.05/13.07/34.84%, Shahaf 2015 언급 모두 원문과 같다 |
| reading_list.md | 카드 2 LiteraryTaste (Chung et al., arXiv 2511.09310) 55%/69%/76%, Fleiss κ 0.14 | 확인됨 | https://arxiv.org/html/2511.09310v1 | 없음. 60명(Upwork), 1인당 100쌍, Fleiss κ 평균 0.1405(−0.018~0.381), ModernBERT 75.8%, 로지스틱 회귀 약 0.62, o4-mini few-shot 약 0.55~0.56, ModernBERT 15개 약 0.69·90개 약 0.76, 진술 선호의 한계 확인. 학회 미정([미확인] 유지가 맞음). 69%는 "작은 모델 일반"이 아니라 ModernBERT 미세조정 값이다(로지스틱 회귀는 15개에서 약 0.54) |
| reading_list.md | 카드 4 Kiritchenko & Mohammad (2017) ACL Short, pp. 465–470 | 확인됨 | https://aclanthology.org/P17-2074/ | 없음. 3,207개, 2N 튜플·항목당 8회·튜플당 10명, 6쌍 중 5쌍, SHR 100회, 0.98 대 0.95(p<.001), 5N 이하에서 차이 큼, 평정척도 10회 = BWS 3N(1.5N 튜플×2) 확인 |
| reading_list.md | 카드 5 K-Humor (Park et al., Findings of EMNLP 2026, pp. 41292–41315) | 확인됨 | https://aclanthology.org/2026.findings-emnlp.1936/ | 없음. 저자 5명, 최불암 시리즈 180개, k=4 검색, Bucket-UCB, 시스템당 60개, GPT-5 판정, 원어민 30명·10쌍+10쌍·리커트 9개, 162승 89패(0.645) [0.58, 0.70], 112승 143패(0.439) [0.38, 0.50] p=0.060, α=0.124, Funny 2.57/2.76/3.30, GPT-5 0.62, No-HDG Overall 3.77 대 3.82, No-Culture 문화 3.33 대 4.97, N=9 확인 |
| reading_list.md | 카드 7 HumorRank (Ajayi & Mitra, arXiv 2604.19786) | 확인됨 | https://arxiv.org/abs/2604.19786 | 사소함. 모델 9개, 300/400 프롬프트, MM, 부트스트랩 200회, 사람 3명 90쌍, τ=0.889, 스위스 3라운드 0.861, 2라운드 0.806, 사람끼리 α 0.334~0.446 확인. 사람+Llama는 단일 판정자 쌍 기준 0.434~0.458, 4인 합산은 0.432. COLM 표기는 arXiv에 없음([미확인] 유지) |
| reading_list.md | 카드 8 Dong, Hu, Collier (2024) Findings of EMNLP pp. 10126–10141 | 확인됨 | https://aclanthology.org/2024.findings-emnlp.592 | 없음. GPT-4 평균 72.5%, EC·OpinionQA 약 60%, 확신 80 이상에서 80%+, PRISM·OpinionQA의 높은 확신 비율 약 10~20%, Prolific 300개·3명, 군중 63.3% 대 GPT-4 62.3% 확인 |
| reading_list.md | 카드 9 Shankar et al. (2024) UIST | 확인됨 | https://arxiv.org/abs/2404.12272 | 없음. 실무자 9명, 판정 16개, 66.46% 대 54.35%, 평가 기준 4개 대 9개, coverage와 FFR의 조화평균, 7.3.1절 criteria drift 확인 |
| reading_list.md | Jentzsch & Kersting (2023) 1,008개 중 90% 이상이 25개 | 확인됨 | https://arxiv.org/abs/2306.04563 , https://aclanthology.org/2023.wassa-1.29 | 수치는 초록과 같다. 정식 게재처가 WASSA 2023이므로 [초록만] 대신 WASSA 판으로 인용하면 된다 |
| reading_list.md | Shahaf, Horvitz, Mankoff (2015) Inside Jokes, KDD 2015, 쌍대 정확도 64~69% | 확인됨 | https://www.erichorvitz.com/phumor.pdf | 없음. 같은 농담 69%, 아무 쌍 64%가 원문에 있다. [초록만, 검색 요약 기준]을 [원문 확인]으로 바꿔도 된다 |
| reading_list.md | Oh, Kim, Lee, Park (2021) Jujeop, SocialNLP 2021, 8.6K개, 네 유형 | 확인됨 | https://aclanthology.org/2021.socialnlp-1.15 | 없음 (pp. 170–177) |
| reading_list.md | KoCoSa (2024) 12.8K | 확인됨 | https://arxiv.org/abs/2402.14428 | 없음. 저자 Yumin Kim 외, arXiv 프리프린트 |
| reading_list.md | K-Viscuit (Park et al., ACL 2025) | 확인됨 | https://arxiv.org/abs/2406.16469 | 없음. 1저자 ChaeHun Park, arXiv 표기 "ACL 2025 camera-ready" |
| reading_list.md | Chakrabarty et al. (2024) Art or Artifice?, CHI '24 | 확인됨 | https://arxiv.org/abs/2309.14556 | 없음. 초록에 "none of the LLMs positively correlate with the expert assessments" |
| reading_list.md | 설계 2: 승률 60:40, 검정력 80%, 양측 α=0.05에 동점 뺀 비교 약 200건 | 확인됨 | (계산) | 정규근사로 n = (1.96×0.5 + 0.8416×√0.24)² / 0.1² ≈ 194이므로 "약 200건"은 맞다. K-Humor CI 폭 ±0.06([0.58, 0.70])도 원문과 같다 |
| research/related_work.md | Ge et al. (2025) Jokeasy, arXiv 2602.09496 | 확인됨 (연도 주의) | https://arxiv.org/abs/2602.09496 , https://dl.designresearchsociety.org/iasdr/iasdr2025/fullpapers/290 | IASDR 2025 게재가 맞고 arXiv에는 2026-02에 올라왔다. "Ge et al. (2025), IASDR 2025"로 학회를 밝힌다. 참가자는 취미 작가 13명과 전문가 5명 |
| research/humor_theory.md | Wenger & Kenett 2501.19361: "서로 다른 LLM끼리가 사람끼리보다 훨씬 비슷함" | 확인됨 (범위 주의) | https://arxiv.org/abs/2501.19361 | 맞다. 다만 유머가 아니라 표준 창의성 검사에서 나온 결과이고 arXiv 프리프린트다. 저자와 제목("We're Different, We're the Same")을 적고 유머 결과가 아니라는 점을 밝힌다 |
| research/humor_theory.md, process/insights.md | Topolinski 2014: 빨리 이해될수록 더 웃김 | 확인됨 (해석 주의) | https://doi.org/10.1080/02699931.2013.863180 | Cognition and Emotion 28(5), 811–821. 펀치라인 단어를 1~15분 전에 미리 보여 주면(처리 유창성) 더 웃겼지만, 바로 직전에 보여 주면 오히려 덜 웃겼다. "이해 속도" 자체를 잰 것이 아니라 유창성 조작이었다는 점을 적는다 |
| research/related_work.md | Dong et al. (2024) Findings of EMNLP: 일치율 약 70%, 확신 높은 표본 80% 이상 | 확인됨 | https://aclanthology.org/2024.findings-emnlp.592 (arXiv 2406.11657) | GPT-4 평균 72.5%(동점 제외), 확신 높은 표본은 약 80% 이상. 다만 어려운 과제(EC, OpinionQA)에서는 약 60%였고, PRISM에서는 확신 높은 표본이 12%뿐이었다. insights #11의 "약 70%" 기준선도 같은 출처라 맞다 |
| research/related_work.md, process/insights.md | Shankar et al. (2024) UIST '24, criteria drift | 확인됨 | https://doi.org/10.1145/3654777.3676450 , https://arxiv.org/abs/2404.12272 | arXiv 페이지에는 학회 표기가 없지만 UIST '24(Article 131)가 맞다. ACM DOI를 함께 적는다 |
| research/related_work.md | Chakrabarty et al. (2025) Can AI writing be salvaged?, CHI '25: 7범주, LAMP | 확인됨 | https://arxiv.org/abs/2409.14509 | 저자는 Chakrabarty, Laban, Wu. LAMP는 편집된 문단 1,057개 |
| research/related_work.md, research/humor_theory.md | Sakabe et al. (2026) Oogiri, AAAI-26: LLM 중하위권, LLM은 참신성·사람은 공감 | 확인됨 | https://ojs.aaai.org/index.php/AAAI/article/view/40567 , https://arxiv.org/abs/2511.09133 | AAAI-26 게재 확인(vol. 40, pp. 32867–32874). reading_list.md의 [미확인] 표시는 풀어도 된다 |
| research/related_work.md | Mirowski et al. (2024) FAccT '24: 코미디언 20명 | 확인됨 | https://arxiv.org/abs/2405.20956 | 고칠 것 없음 |
| research/related_work.md, research/humor_theory.md | Zhang et al. (2024) NeurIPS D&B: 캡션 220만, 평정 2.5억, 밴딧 | 확인됨 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/e297fb6cd1690ee5b39c5bb4c58ad801-Abstract.html | 초록의 "over 250 million ratings, 2.2 million captions"와 맞다. NeurIPS 2024 D&B 게재 확인(reading_list.md의 [미확인]은 풀어도 된다. 2.8억은 표에서 합산한 값으로 보인다) |
| research/related_work.md | Wu, Weber, Müller (2025) IUI '25 | 확인됨 | https://arxiv.org/abs/2501.11433 | 제목 "One Does Not Simply Meme Alone"을 적는다 |
| research/related_work.md, research/humor_theory.md | Gorenz & Schwarz (2024) PLOS ONE: ChatGPT 3.5 농담이 사람과 비슷하거나 높음 | 확인됨 | https://doi.org/10.1371/journal.pone.0305364 | 고칠 것 없음 |
| research/related_work.md | Chakrabarty et al. (2024) Art or Artifice?, CHI '24: LLM 판정이 전문가와 양의 상관 없음 | 확인됨 | https://arxiv.org/abs/2309.14556 | 고칠 것 없음 |
| research/related_work.md | Ramos et al. (2020) Interactive machine teaching, HCI 저널 | 확인됨 | https://doi.org/10.1080/07370024.2020.1734931 | Human–Computer Interaction 35(5–6), 413–451 |
| research/related_work.md | Zou & Xu (2026): 전문가 CoT 주석 약 100개, 동료심사 전 | 확인됨 | https://arxiv.org/abs/2605.25977 | 제목 "Creative Quality Alignment: Expert Tacit Knowledge Transfer via Chain-of-Thought Fine-Tuning", 2026-05-25. [P] 표시는 맞다 |
| research/related_work.md, research/humor_theory.md | Hessel et al. (2023) ACL Best Paper, 매칭 과제에서 사람보다 약 30%p 낮음 | 확인됨 | https://aclanthology.org/2023.acl-long.41 | 고칠 것 없음 |
| research/related_work.md | Gordon et al. (2021) Disagreement Deconvolution, CHI '21 | 확인됨 | https://doi.org/10.1145/3411764.3445423 | 예: 독성 분류에서 ROC AUC 0.95가 0.73으로 내려간다 |
| research/related_work.md | Gordon et al. (2022) Jury Learning, CHI '22 | 확인됨 | https://arxiv.org/abs/2202.02950 | 고칠 것 없음 |
| research/related_work.md | Kirk et al. (2024) PRISM, NeurIPS D&B | 확인됨 | https://arxiv.org/abs/2404.16019 | 고칠 것 없음 |
| research/related_work.md | Zhong et al. (2024) CVPR, Oogiri-GO 다국어 | 확인됨 | https://openaccess.thecvf.com/content/CVPR2024/html/Zhong_Lets_Think_Outside_the_Box_Exploring_Leap-of-Thought_in_Large_Language_CVPR_2024_paper.html | arXiv 페이지는 "Technical report"로 표기하지만 CVPR 2024 게재가 맞다 |
| research/related_work.md | Murakami et al. (2025) Oogiri-Master | 확인됨 | https://arxiv.org/abs/2512.21494 | arXiv 프리프린트(2025-12-25). [P]가 맞다 |
| research/related_work.md, process/insights.md | Shaib et al. (2025) Measuring AI Slop: slop은 AI 작성 여부와 별개 | 확인됨 | https://arxiv.org/html/2509.19163v1 | 서론에 "text can be perceived as 'slop' even when not generated by AI, and not all AI-generated text reads as 'slop'"라고 나온다. 다만 정의 자체는 "low-quality AI-generated text"에서 출발하고, 사람 글과 AI 글을 직접 비교한 실험은 없다. arXiv v3(2026-10), 미게재 |
| research/related_work.md | Jakesch et al. (2023) PNAS: AI 글 판별 휴리스틱은 틀리기 쉬움 | 확인됨 | https://doi.org/10.1073/pnas.2208839120 | PNAS 120(11), 참가자 4,600명 |
| research/related_work.md | Russell et al. (2025) ACL: LLM을 자주 쓰는 사람은 AI 글을 잘 탐지 | 확인됨 | https://aclanthology.org/2025.acl-long.267 | 고칠 것 없음 |
| research/related_work.md | Park et al. (2026) K-Humor, Findings of EMNLP 2026: 다중 에이전트가 단일 프롬프트보다 나음, 사람이 창의성에서 앞섬 | 확인됨 | https://aclanthology.org/2026.findings-emnlp.1936/ | 초록과 맞다. 세부 숫자는 reading_list 쪽 검사를 따른다 |
| research/humor_theory.md | Shahaf, Horvitz, Mankoff (2015) Inside Jokes, KDD: 같은 농담이면 읽기 쉬운 쪽이 이김, 핵심 단어를 뒤로 미룸, 다른 농담끼리는 고유명사·3인칭이 적은 쪽이 이김, 농담 단어가 적음, "다리" 단어 | 확인됨 | https://www.erichorvitz.com/phumor.pdf | 원문 PDF로 모두 확인. 다만 핵심 단어 위치는 "some evidence"(약한 근거) 수준이다. 쌍대 정확도 69%(같은 농담)와 64%(아무 쌍)도 맞아서 reading_list.md의 [초록만] 표시는 [원문 확인]으로 바꿔도 된다 |
| research/humor_theory.md | Radev et al. (LREC 2016): 부정 감성·사람 중심성, Inside Jokes와 감성 방향이 반대 | 확인됨 | https://aclanthology.org/L16-1076/ | Inside Jokes에서는 웃긴 캡션이 더 긍정적이어서 방향이 반대라는 설명이 맞다 |
| research/humor_theory.md | Zhou et al. (2025): 67% → 82.4%, 페르소나 거의 효과 없음 | 확인됨 | https://arxiv.org/abs/2502.20356 | arXiv 프리프린트이고 게재처는 표기되지 않았다 |
| research/humor_theory.md | Jentzsch & Kersting: 1,008개 중 90% 이상이 25개의 변형 | 확인됨 | https://arxiv.org/abs/2306.04563 (WASSA 2023: https://aclanthology.org/2023.wassa-1.29) | 게재처 WASSA 2023을 적는다 |
| research/humor_theory.md | 양성 위반 이론(McGraw & Warren 2010), Ruch 3WD, GTVH(Attardo & Raskin) | 확인됨 (표준 문헌, 원문은 열지 않음) | https://doi.org/10.1177/0956797610376073 | McGraw & Warren 2010은 Psychological Science 21(8)이다. GTVH는 Attardo & Raskin 1991, Humor 4(3–4)로 연도를 적는다 |
| process/insights.md | #25 Cunningham & Derks 2005: 역U보다 빠른 이해가 지지됨 | 확인됨 | https://doi.org/10.1515/humr.2005.18.4.389 | Humor 18(4). 이해 지연과 웃김은 대체로 부(-)의 선형 관계였고 역U는 없었다 |
| process/insights.md | #23 Kiritchenko 2017: 한 응답으로 쌍 비교 6개 중 5개, 60:40에 약 200건 | 확인됨 | https://aclanthology.org/P17-2074/ | "five out of six"는 원문에 있다. 200건은 논문 값이 아니라 계산값이다(정규근사로 약 194건). [계산]이라고 표시한다 |
| process/insights.md | #12 criteria drift (Shankar 2024), #13 Shaib 2025 | 확인됨 | 위 행 참조 | 고칠 것 없음 |
| research/related_work.md | CHI 2027 Posters 마감 2027-01-21 | 확인됨 | https://chi2027.acm.org/authors/posters/ | 공식 페이지에 2027-01-21 AoE로 나온다. "검색 요약으로만 확인" 표시는 지워도 된다 |
| 개선안 | Zhang et al. (2024) NYCC: Claude-3-Opus 54.4%(GPT judge), 크라우드 35.4%(본문 34%), 전 New Yorker 편집자 1.6%, 평균 1.214 / 상위 10개 1.824, 하위 50% 약 85표, group 비교가 pairwise보다 정확, A 위치 편향 | 확인됨 | https://arxiv.org/html/2406.10522v2 | 없음. 본문 34%와 표 35.4%의 불일치 지적도 정확합니다. 학회 표기(NeurIPS 2024 D&B)는 arXiv 페이지에 없으니 따로 확인 필요 |
| 개선안 | Verbalized Sampling (arXiv 2510.01171): 농담 다양성 Direct 1.83, Sequence 2.93, VS 3.01(4점), 1.6~2.1배, "확률 0.10 미만" | 확인됨 | https://arxiv.org/html/2510.01171v3 | 1.6~2.1배는 사람 평가가 아니라 자동 의미 다양성 지표에서 나온 값이라는 점만 구분해 적으면 좋습니다 |
| 개선안 | LiteraryTaste (arXiv 2511.09310): ModernBERT 약 0.76(90쌍), MLP 약 0.72, few-shot·profile LLM 0.55~0.62, LLM 곡선 평탄, 집단 zero-shot 약 0.68, Fleiss κ 평균 0.14 | 확인됨 | https://arxiv.org/html/2511.09310v1 | 없음. 0.62 쪽은 o4-mini-Synth(프로필 합성, 0.614)이고 일반 few-shot은 0.55~0.56. "평탄한 LLM 곡선"은 o4-mini-Synth 하나만 시험한 결과 |
| 개선안 | K-Humor (Park et al., Findings of EMNLP 2026): HDG k=4, 원어민 30명, baseline 대비 65%, 사람 대비 44%, GPT-5 judge 62%, Distinct-n·self-BLEU 사용 | 확인됨 | https://aclanthology.org/2026.findings-emnlp.1936/ | 없음 (표 2·4·11: 162승 89패, 112승 143패 p=0.060, LLM judge 31승 19패 0.620) |
| 개선안 | Kiritchenko & Mohammad (2017) ACL: 평정척도 항목당 10회, BWS 3N으로 같은 신뢰도(약 30%), SHR 0.98 대 0.95, 응답이 적을 때(≤5N) 우위가 큼 | 확인됨 | https://aclanthology.org/P17-2074/ | "항목당 약 10회가 필요했다"는 원문에서 평정척도를 10회로 모은 설정을 기준으로 삼은 것이라, "10회로 얻는 신뢰도"라고 쓰는 편이 정확합니다 |
| 개선안 | HumorSkills (Kim & Chilton, arXiv 2502.07981): 사람 상위 캡션(약 2.35)과 0.08점 차(p=0.053), GPT-4o(약 2.06) 유의하게 이김, ablation 없음, 공감 상황 단계 | 확인됨 | https://arxiv.org/html/2502.07981 | 없음. 2.35·2.06은 표 1 계수로 계산한 값. arXiv판에는 학회 표기가 없음 |
| 개선안 | lmfaoooo (arXiv 2606.00022): SemEval-2026 Task 1 1위, pairwise 선호 모델로 선택, 판단 2.5K건 공개 | 확인됨 | https://arxiv.org/abs/2606.00022 | 1위는 영어·중국어 서브태스크(스페인어 2위)라고 밝히면 정확합니다 |
| 개선안 | Artificial Hivemind (Jiang et al., arXiv 2510.22954): 질의 79%가 0.8 초과, 25개 모델 간 71~82%, min-p·고온도는 극단 반복만 줄임 | 확인됨 | https://arxiv.org/html/2510.22954 | "텍스트를 붕괴시켰다"는 고온도에만 해당합니다(min-p 아님). 전체 연구 대상은 70개 이상 모델, 본문 상세는 25개 |
| 개선안 | Multilingual Hivemind (NeurIPS 2026) [미검증] | 확인됨 | https://neurips.cc/virtual/2026/164689 | [미검증] 표시를 지워도 됩니다. 오픈웨이트 모델 23개, 13개 언어에서 효과가 "넓게 퍼져 있지만 정도가 고르지 않음" |
| 개선안 | Cards Against LLMs (Fettach et al., arXiv 2604.08757): 모델끼리가 사람과보다 더 자주 일치 | 확인됨 | https://arxiv.org/abs/2604.08757 | 없음 (9,894라운드, 모델 5개) |
| 개선안 | Sakabe et al. (arXiv 2511.09133): LLM은 사람 하위~중위, Empathy 부족, LLM judge는 Novelty·사람은 Empathy 중시 | 확인됨 | https://arxiv.org/abs/2511.09133 | 없음. 학회(AAAI-26)는 arXiv 페이지에 표기 없음 |
| 개선안 | Rosenbusch, Evans, Zeelenberg (2022): 가장 큰 몫은 사람 × 농담 상호작용 | 확인됨 | https://research.vu.nl/en/publications/the-relative-importance-of-joke-and-audience-characteristics-in-e/ | 없음 (연구 5 기준. 연구 1~4는 상호작용을 따로 추정하지 못함) |
| 개선안 | Muchnik, Aral, Taylor (2013) Science: 긍정 신호 하나가 최종 평점을 25% 올림 | 확인됨 | https://pubmed.ncbi.nlm.nih.gov/23929980/ | 없음 (긍정 평가 확률 +32%, 최종 평점 평균 +25%. 부정 조작은 상쇄됨) |
| 개선안 | Wang, Rothschild, Goel, Gelman: Xbox 옵트인 + MRP가 전통 여론조사 수준, "남성 약 93%, 18~29세 약 65%" [미검증] | 확인됨 | https://sites.stat.columbia.edu/gelman/research/unpublished/forecasting-with-nonrepresentative-polls.pdf | [미검증]을 지워도 됩니다. 원문: 18~29세 65%(출구조사 19%), 남성 93%(유권자 47%). 정식 출판은 International Journal of Forecasting (2015) |
| 개선안 | Human or Not (Jannai et al., arXiv 2305.20010): 2분 대화, 가입 없음, 리더보드 없음, 첫 달 150만 명 이상, 인구통계 미수집 | 확인됨 | https://arxiv.org/abs/2305.20010 | 없음. "32%는 구분 못 함"(PR Newswire, 2023-05-31)은 전체 오답률(정답 68%)을 바꿔 말한 것 |
| 개선안 | Cantone & Tomaselli (arXiv 2204.01887): 작은 동질성만으로도 같은 비용의 무작위 표본보다 신뢰도가 떨어질 수 있다는 시뮬레이션 | 확인됨 | https://arxiv.org/abs/2204.01887 | 서론의 문장과 일치합니다. 다만 동질성이 낮을 때는 오히려 약간 낫다는 결과도 있어 "결과는 엇갈림"을 덧붙이면 정확합니다 |
| 개선안 | ISER Survey Futures WP 28 (Maslovskaya et al. 2026): 슈퍼 시드 체인 3개가 91.8% [미검증] | 확인됨 | https://www.iser.essex.ac.uk/research/publications/working-papers/survey-futures/28 | 초록에서 확인됩니다. 단 "온라인 또래 모집"이 아니라 확률 패널 시드로 18~24세를 모은 RDS 연구입니다 |
| 개선안 | Pew (2020) 흔한 점검(주의문항·speeding)만으로는 가짜 응답 대부분을 못 잡음 | 확인됨 | https://www.pewresearch.org/methods/2020/02/18/two-common-checks-fail-to-catch-most-bogus-cases/ | 없음 (두 점검을 다 써도 가짜 응답의 76%가 통과) |
| 개선안 | Cockburn, Gutwin, Dix (2018) HARK No More | 확인됨 | https://pure.cardiffmet.ac.uk/en/publications/hark-no-more-on-the-preregistration-of-chi-experiments/ | "CHI 2018"보다는 CHI 2018 Extended Abstracts(alt.chi)가 정확합니다 |
| 개선안 | Li, Gajos, Reinecke (2018): 끝 화면 개인 성과와 사회적 비교가 참여를 끌어냄 | 확인됨 | https://iis.seas.harvard.edu/papers/li18volunteer.pdf | 없음 (CHI 2018, Volunteer-Based Online Studies With Older Adults and People with Disabilities) |
| 개선안 | Reinecke & Gajos (2015) LabintheWild, CSCW '15 | 확인됨 | https://www.eecs.harvard.edu/~kgajos/papers/2015/reinecke15labinthewild.shtml | 없음 |
| 개선안 | Berger & Milkman (2012) JMR: 즐거움 같은 고각성 감정이 공유를 늘림 | 확인됨 | https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf | 없음 (경외·분노·불안. 연구 2a에서 재미(amusement) 조작) |
| 개선안 | Doshi & Hauser (2024) Science Advances: AI가 개인 창의성은 높이고 집단 다양성은 줄임 | 확인됨 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532 | 없음 |
| 개선안 | Jentzsch & Kersting (2023) WASSA: 1,008개 중 90% 이상이 같은 25개 | 확인됨 | https://aclanthology.org/2023.wassa-1.29 | 없음 |
| 개선안 | Hessel et al. (2023) ACL Best Paper | 확인됨 | https://aclanthology.org/2023.acl-long.41 | 없음 |
| 개선안 | Deng et al. (2023) Findings of EMNLP, annotator embedding | 확인됨 | https://aclanthology.org/2023.findings-emnlp.832 | 없음 |
| 개선안 | LoRe (Bose et al., arXiv 2504.14439) 저랭크 개인화 보상 모델 | 확인됨 | https://arxiv.org/abs/2504.14439 | 없음 |
| 개선안 | Oogiri-GO (Zhong et al., arXiv 2312.02439), HF YANS-official/ogiri-bokete | 확인됨 | https://arxiv.org/abs/2312.02439 ; https://huggingface.co/datasets/YANS-official/ogiri-bokete | 둘 다 응답별 좋아요 수가 있습니다. HF판은 오다이당 상위 10개 응답만 남겨 "이미지별 투표 분포"로 쓰기에는 잘린 분포입니다 |
| 개선안 | ACL checklist (2026.acl-long.752): 참여자 지시문, 모집, AI 보조 사용 항목 | 확인됨 | https://aclanthology.org/attachments/2026.acl-long.752.checklist.pdf | Responsible NLP Checklist의 D1, D2, E1 항목이 맞습니다(특정 논문의 제출본) |
| 개선안 | CHI 2026 Posters: 1단 최대 6쪽(참고문헌 제외) | 확인됨 | https://chi2026.acm.org/2026/01/09/finalizing-poster-submissions/ | 없음 |
| 개선안 | Hewitt, 학부 연구자 안내 | 확인됨 | https://cs.columbia.edu/~johnhew/undergrad-researchers.html | 없음 |
| 재미란 무엇인가.md | Gorenz & Schwarz(2026, *JESP*) 999명, 실험 4개, 흐린 밈 0.65점, 운율·두운 76.45% | 확인됨 | https://www.psypost.org/comedy-is-funnier-when-it-is-easier-to-process-new-psychology-study-finds/ | 숫자는 모두 맞습니다(248+273+206+272=999, 0.65점은 0~6 척도, 76.45%는 운율 78.38%와 두운 74.53%를 합친 값). 논문 제목은 "Is comedy funnier when it is easier to process? The interplay of fluency and coherence in humor appreciation"입니다. 효과를 완전히 설명한 것은 "유창성과 일관성(coherence)"이라고 적는 편이 정확합니다. 원문은 확인하지 못했고 2차 보도 기준입니다 |
| 재미란 무엇인가.md | 일반인 블라인드 평가에서 약 70%가 ChatGPT 농담을 더 웃기다고 평가, Onion 헤드라인과 차이 없음 [미검증] | 확인됨 | https://doi.org/10.1371/journal.pone.0305364 | 원문은 Gorenz & Schwarz(2024), *PLOS ONE*입니다. 평가자의 69.5%가 쌍대비교에서 AI 쪽을 더 웃기다고 봤고, Onion과 평균 차이는 없었습니다. 출처를 PLOS ONE 원문으로 바꾸고 [미검증]을 떼면 됩니다 |
| 재미란 무엇인가.md | 암묵지는 "연속적 결합" 때문에 암묵적 (arXiv 2603.15238) | 확인됨 | https://arxiv.org/abs/2603.15238 | Quan Cheng(2026) "Why the Valuable Capabilities of LLMs Are Precisely the Unexplainable Ones" 4.3절에 그대로 있습니다("not a quantitative problem ... but a structural problem", continuously coupled). 단독 저자 프리프린트라는 점을 적으면 됩니다 |
| 재미란 무엇인가.md | Warren, Barsky, McGraw(2021, PSPR) 위반·양성·동시성은 가르고 놀람·우월감은 못 가름, 이론 20개 이상 | 확인됨 | https://doi.org/10.1177/1088868320961909 | PSPR 25(1), 41–65 |
| 재미란 무엇인가.md | Warren & McGraw 6개 연구, BVT가 불일치보다 잘 가름 | 확인됨 | https://experts.arizona.edu/en/publications/differentiating-what-is-humorous-from-what-is-not/ | JPSP 110(3), 407–430, 2016. 본문에 연도를 넣으면 좋습니다 |
| 재미란 무엇인가.md | Kant & Norman(2019) BVT 비판, 권력 높은 참가자가 공격적 농담을 덜 부적절하고 덜 웃기게 평가 | 확인됨 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6593112/ | 실증 결과는 Knegtmans et al.(2018)의 것이라 이름을 함께 적으면 정확합니다 |
| 재미란 무엇인가.md | Westwood의 McGraw & Warren(2010) 재검증 | 확인됨 | https://humanities.uct.ac.za/media/251707 | UCT 학생 연구로 존재와 "방법론적 수정" 서술은 확인했고, 결과는 문서가 열리지 않아 확인하지 못했습니다(본문 표기와 같습니다) |
| 재미란 무엇인가.md | THInC(arXiv 2409.01232)를 통한 Suls 2차 인용 | 확인됨 | https://arxiv.org/abs/2409.01232 | De Marez, Winters, Rigouts Terryn(2024), CREAI 2024. Suls 인용 여부는 본문을 열지 못해 확인하지 못했습니다 |
| 재미란 무엇인가.md | Hurley, Dennett, Adams(2011) *Inside Jokes* 디버깅 기제 | 확인됨 | https://now.tufts.edu/2012/04/10/everyones-comedian | MIT Press 2011 |
| 재미란 무엇인가.md | Gervais & Wilson(2005) 웃음의 진화 | 확인됨 | https://pubmed.ncbi.nlm.nih.gov/16519138/ | Quarterly Review of Biology |
| 재미란 무엇인가.md | 조국현 2015 '구조 만들기/급소 찌르기' | 확인됨 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002066453 | 텍스트언어학 39, 313–340 |
| 재미란 무엇인가.md | Cunningham & Derks(2005, HUMOR) 역U 대 expert skill, 두 실험, 주로 음의 선형 | 확인됨 | https://doi.org/10.1515/humr.2005.18.4.389 | HUMOR 18(4), 389–404 |
| 재미란 무엇인가.md | 이탈리아 성인 238명, 농담 단위 정적 관계·농담 간 약함 | 확인됨 | https://doi.org/10.1515/humor-2023-0020 | Heintz, Forabosco, Dionigi, Cioni(2023), HUMOR 36(2). 저자·연도를 본문에 넣으면 좋습니다 |
| 재미란 무엇인가.md | Topolinski(2014) 펀치라인 단어 15분·1분 전 노출은 더 웃김, 직전 노출은 덜 웃김, 셋업 노출 효과 없음, 서체로 재현 | 확인됨 | https://doi.org/10.1080/02699931.2013.863180 | Cognition and Emotion 28(5), 811–821 |
| 재미란 무엇인가.md | fMRI 연구(n=24), 75%가 통찰감 보고 (Tian et al. 2017) | 확인됨 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5651280/ | Frontiers in Psychology 2017, 33명 모집 중 24명 분석 |
| 재미란 무엇인가.md | 시각 말장난, 해소의 갑작스러움 (PMC9955919) | 확인됨 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9955919/ | Tschacher & Haken(2023) "A Complexity Science Account of Humor", *Entropy* 25(2). 저자명을 넣으면 좋습니다 |
| 재미란 무엇인가.md | 중국 스탠드업 828편, 타이밍이 불일치보다 잘 예측, 최고점 위반이 중요 (arXiv 2605.00143) | 확인됨 | https://arxiv.org/abs/2605.00143 | Ma et al.(2026) "Timing is Everything: Temporal Scaffolding of Semantic Surprise in Humor" |
| 재미란 무엇인가.md | Rosenbusch, Evans, Zeelenberg(2022) N=118~54,905, 평가자/재료 38.75/11.10, 33.68/7.09, 24.31/8.45, 23.15/16.55, 연구 5 자극 105개·평정 85,785건, 20.05/13.07/34.84 | 확인됨 | https://doi.org/10.1177/09567976221098595 | 원문 표 2와 연구 5 결과와 모두 일치합니다. Psychological Science 33(9), 1386–1394 |
| 재미란 무엇인가.md | Vessel et al.(2018, *Cognition*) 자연 경관·얼굴은 일치도 높고 건축·예술은 낮음, 개인 내 일관성 차이 없음 | 확인됨 | https://doi.org/10.1016/j.cognition.2018.06.009 | Cognition 179, 121–131 |
| 재미란 무엇인가.md | Murakami et al.(2026, EMNLP) 오오기리 군집, 전체 점수와 LLM 상관 Claude Sonnet 4.5 −0.26, GPT-5.1 −0.22, Gemini 3 Pro −0.36, 긴 응답·어휘 다양성·슬랭 선호, persona로 군집 쪽 이동 | 확인됨 | https://arxiv.org/abs/2601.03103 | "Who Laughs with Whom?", EMNLP 2026 Main 채택. 수치 모두 일치합니다 |
| 재미란 무엇인가.md | Zhou et al.(2025) 67% → 82.4%, persona 효과 미미, crowd 선호 파인튜닝 효과 큼 | 확인됨 | https://arxiv.org/abs/2502.20356 | 프리프린트 |
| 재미란 무엇인가.md | LiteraryTaste 개인 예측 few-shot LLM 55~62%, 직접 학습 모델 우세 | 확인됨 | https://arxiv.org/abs/2511.09310 | few-shot 약 0.55~0.56, profile(o4-mini-Synth) 약 0.615, ModernBERT 75.8% |
| 재미란 무엇인가.md | Cabitza et al.(2023, AAAI) perspectivism | 확인됨 | https://doi.org/10.1609/aaai.v37i6.25840 | "Toward a Perspectivist Turn in Ground Truthing for Predictive Computing", AAAI 37(6), 6860–6868 |
| 재미란 무엇인가.md | Goree et al.(AAAI) PIAA, 평균 모델이 일부 사용자를 덜 대표 [미검증] | 확인됨 | https://ojs.aaai.org/index.php/AAAI/article/view/26395 | Goree, Khoo, Crandall(2023) "Correct for Whom?", AAAI 37. 초록과 일치하므로 [미검증]을 떼도 됩니다 |
| 재미란 무엇인가.md | Caillois 놀이 4분류와 paidia-ludus | 확인됨 | https://en.wikipedia.org/wiki/Man,_Play_and_Games | 고전 |
| 재미란 무엇인가.md | Sutton-Smith 수사(rhetoric), Henricks 2020 | 확인됨 | https://mycourses.aalto.fi/pluginfile.php/1259516/course/section/158265/Henricks%20-%20Play%20Studies%20A%20Brief%20History%20%282020%29.pdf | frivolity는 Sutton-Smith(1997) *The Ambiguity of Play*의 일곱 수사 중 하나가 맞습니다. 1차 출처로 이 책을 적으면 [미검증]을 뗄 수 있습니다 |
| 재미란 무엇인가.md | Koster 재미 정의, Grand Text Auto 비판 | 확인됨 | https://www.raphkoster.com/gaming/atof/theoryoffun.pdf | 원전은 *A Theory of Fun for Game Design*(2004) |
| 재미란 무엇인가.md | Lazzaro Hard/Easy/Serious/People Fun, amusement는 People Fun | 확인됨 | https://www.oreilly.com/library/view/game-usability/9780123744470/K16163_C020.xhtml | *Game Usability*(2008) 20장 "The Four Fun Keys". 본문의 USP PDF 링크는 지금 내용이 열리지 않으니 O'Reilly 페이지로 바꾸는 편이 낫습니다 |
| 재미란 무엇인가.md | MDA 8가지 미학, 유머 없음 | 확인됨 | https://users.cs.northwestern.edu/~hunicke/MDA.pdf | Hunicke, LeBlanc, Zubek(2004) |
| 재미란 무엇인가.md | Silvia 평가이론(새로움-복잡성 + 대처 가능성), Turner & Silvia(2006) 흥미와 즐거움 무관 | 확인됨 | https://doi.org/10.1111/j.1751-9004.2009.00210.x | Silvia & Kashdan(2009) SPPC 3/5. 이해 불가일 때 오는 것은 "짜증"보다 "혼란, 불안, 불편"이 원문 표현입니다 |
| 재미란 무엇인가.md | Kang et al.(2009) 호기심과 보상 영역, 희소 자원 지불, 1~2주 뒤 기억 | 확인됨 | https://pubmed.ncbi.nlm.nih.gov/19619181/ | Psychological Science 20(8) |
| 재미란 무엇인가.md | Ryan, Rigby, Przybylski(2006) 유능감·자율성·관계성 | 확인됨 | https://doi.org/10.1007/s11031-006-9051-8 | Motivation and Emotion 30 |
| 재미란 무엇인가.md | Cowen & Keltner(2017) 영상 2,185개, 27범주, 연속적 경계 | 확인됨 | https://pubmed.ncbi.nlm.nih.gov/28874542/ | PNAS 114(38) |
| 재미란 무엇인가.md | 구성주의 반론 (PMC6014873) | 확인됨 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6014873 | Barrett, Khan, Dy(2018) Trends in Cognitive Sciences 논평 |
| 재미란 무엇인가.md | Schmidhuber 압축 진보 (2010 PDF, arXiv 0812.4360) | 확인됨 | https://arxiv.org/abs/0812.4360 | 0812.4360은 "Driven by Compression Progress"(2008), PDF는 IEEE TAMD 2010 논문 |
| 재미란 무엇인가.md | Oudeyer et al.(2007) 학습 진보 최대 상황 추구, 너무 쉬운·학습 불가 상황 회피 | 확인됨 | https://doi.org/10.1109/TEVC.2006.890271 | IEEE Trans. Evolutionary Computation 11(2), 265–286 |
| 재미란 무엇인가.md | Kiverstein et al.(2019) 감정가와 예측오차 감소 속도 | 확인됨 | https://doi.org/10.1007/s11229-017-1583-9 | "The feeling of grip", Synthese 196(7), 2847–2869 |
| 재미란 무엇인가.md | Deterding et al.(2022) 비디오게임 적용 | 확인됨 | https://doi.org/10.3389/fpsyg.2022.924953 | "Mastering uncertainty", Frontiers in Psychology 13 |
| 재미란 무엇인가.md | Reber, Schwarz, Winkielman(2004) 유창성과 미적 쾌 | 확인됨 | https://doi.org/10.1207/s15327957pspr0804_3 | PSPR 8(4) |
| 재미란 무엇인가.md | 이중경로(pleasure 대 interest) 논의 (Consoli 2017) | 확인됨 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5519602/ | Consoli(2017) Graf & Landwehr 모델에 대한 논평 |
| 재미란 무엇인가.md | MAYA: 전형성과 새로움이 함께 선호를 설명하되 서로 억제 | 확인됨 | https://research.vu.nl/en/publications/most-advanced-yet-acceptable-typicality-and-novelty-as-joint-pred/ | Hekkert, Snelders, van Wieringen(2003) British Journal of Psychology |
| 재미란 무엇인가.md | 권순재(2017) 정보시스템 재미 4차원(사회성, 만족감, 성취감, 열광) | 확인됨 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002214058 | 정보시스템연구 26(1) |
| 재미란 무엇인가.md | 한국판 성인놀이성 척도, 재미신념·주도성·반응성 → 재미추구 | 확인됨 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002359535 | 이순행, 이희연, 정미라(2018) 한국심리학회지: 건강 23(2) |
| 재미란 무엇인가.md | 윤형섭(2011) 게임 재미 4계층 AHP, 87명, 시장점유율 순위와 일치 | 확인됨 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001590749 | 인문콘텐츠 22. 시장점유율 일치는 저자 주장입니다 |
| 재미란 무엇인가.md | 이종현(2020) 의미·재미·심미 3중 구조 | 확인됨 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002609220 | 인문콘텐츠 57 |
| 재미란 무엇인가.md | 풍물 연행 신명 근거이론 연구 | 확인됨 | https://www.koreascience.kr/article/JAKO202624536154337.page | 이연미, 이수연(2026) 인간행동과 음악연구 23(2), 13명 면담 |
| 재미란 무엇인가.md | 개그콘서트가 말장난에서 서사를 통한 웃음으로 이동 | 확인됨 | https://doi.org/10.5392/JKCA.2012.12.01.138 | 홍경수, 조의진(2012) 한국콘텐츠학회논문지 12(1). 저자를 본문에 넣으면 좋습니다 |
| 재미란 무엇인가.md | 동음이의 익살이 예나 지금이나 가장 친근한 말장난 | 확인됨 | https://www.earticle.net/Article/A55329 | 전병용(2006) 동양고전연구 24 |
| 재미란 무엇인가.md | Kim & Plester(2019) 한국 기업 3곳, 상급자 유머 163건 대 하급자 40건, 웃어 줄 의무 | 확인됨 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6330304/ | Frontiers in Psychology 9:2643(2019년 1월 온라인 게재). 163/40은 관찰된 유머 사례 수입니다 |
| 재미란 무엇인가.md | Jiang et al.(2019) 동아시아 유머 태도 리뷰 | 확인됨 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6361813/ | "Cultural Differences in Humor Perception, Usage, and Implications", Frontiers in Psychology |
| 재미란 무엇인가.md | K-Humor 단일 프롬프트보다 유창성·문화 적절성 우세, 사람 농담이 핵심 창의 차원에서 더 강함 | 확인됨 | https://aclanthology.org/2026.findings-emnlp.1936/ | Park et al., Findings of EMNLP 2026, pp. 41292–41315 |
| 재미란 무엇인가.md | KoCoSa GPT-4 zero-shot 균형정확도 약 73, 사람 80.2 | 확인됨 | https://arxiv.org/abs/2402.14428 | 73.2 대 80.2, 대화 12,824개. 학회 게재 표기는 없는 프리프린트입니다 |
| 재미란 무엇인가.md | Doshi & Hauser(2024, *Science Advances*) AI 사용 이야기가 서로 더 비슷 | 확인됨 | https://pubmed.ncbi.nlm.nih.gov/38996021/ | Science Advances 10, eadn5290 |
| 재미란 무엇인가.md | Wenger & Kenett(2025) LLM끼리 유사도가 사람끼리보다 높고, 창의성 시스템 프롬프트로도 사람 수준에 못 미침 | 확인됨 | https://arxiv.org/abs/2501.19361 | "We're Different, We're the Same", 5.3절 표 7(사람 0.738 대 최고 0.576). 프리프린트 |
| 재미란 무엇인가.md | Artificial Hivemind 25개 모델 간 유사도 71~82%, temperature·min-p로 해결 안 됨 | 확인됨 | https://arxiv.org/abs/2510.22954 | 본문 상세 분석이 25개 모델(전체 70개 이상). min-p에서도 61.2% 쌍이 0.8 초과 |
| 재미란 무엇인가.md | Jentzsch & Kersting(2023) 1,008개 중 90% 이상이 같은 25개 | 확인됨 | https://aclanthology.org/2023.wassa-1.29 | WASSA 2023, pp. 325–340 |
| 재미란 무엇인가.md | Mirowski et al.(2024) 코미디언 20명, "1950년대 크루즈 쇼 코미디" | 확인됨 | https://arxiv.org/abs/2405.20956 | FAccT '24. 원문 표현은 "but a bit less racist"가 이어집니다 |
| 재미란 무엇인가.md | Shaib et al. slop은 AI 작성 여부 탐지와 별개 | 확인됨 | https://arxiv.org/abs/2509.19163 | 원문: "recognizing slop differs from AI-text detection in general". 프리프린트(v3, 2026-10) |

## 반영 (2026-11-29)

위 "문제 있는 인용" 36건과 "먼저 고칠 것" 8번의 표시 해제를 아래 6개 문서에 반영했습니다. 한 줄에 하나씩, 파일, 고치기 전 → 고친 뒤 순서로 적습니다.

### research/reading_list.md (12건)
- 카드 6 학회: "NeurIPS 2024 D&B (`related_work.md` 기준 … [미확인])" → "NeurIPS 2024 Datasets & Benchmarks (NeurIPS 37, pp. 125264–125286)"
- 카드 6 결과: "LLM 판정 기준 … 54.4%, 군중 35.4%" → "LLM(GPT-4 Turbo) 판정 기준 54.4%, 군중 35.4%(표 4 값, 본문은 34%)"
- 카드 6 결과: "17.03% → 4.95% … DPO가 가장 나았다" → "10회차 24.73% 정점 뒤 4.95%로 하락, 미세조정 방법(Mistral) 가운데 DPO가 Best Pick에서 가장 나았지만 GPT-4o·Claude 0-shot에는 못 미침, 전체 승률은 BoN이 더 높음"
- 카드 10 학회: "AAAI-26 (… [미확인])" → "AAAI-26 (AAAI 40, pp. 32867–32874)"
- 카드 10 방법: "0~4점으로 평정" → "0~4점으로 평정(초록에는 5-point로 적혀 원문 안에서 어긋남)"
- 카드 3 학회: "ICCC 2026 (arXiv 2502.07981, 2025)" → arXiv v1 제목("AI Humor Generation: Cognitive, Social and Creative Skills for Effective Humor")과 학회 표기 없음을 구분해 적음
- 카드 3 확인 수준: "4.4절의 p=0.022와 표 2의 p 값이 다름" → "대상 외 이미지(카메라롤) 연구의 4.4절 p=0.022와 표 2 p=0.000이 다름"
- 먼저 읽을 5편 2번: "작은 모델 … 46%와 가장 직접 비교할 수 있는 결과" → "ModernBERT-large 미세조정 … 쌍대 선택(우연 50%)과 통과/탈락 일치율이라 직접 비교할 수 없음"
- 카드 2 쓸 점: "46%는 few-shot 결과(약 55%)와 같은 범위" → "직접 비교할 수 없고 κ로 비교해야 함, 방향만 같음" (insights #21과 같은 서술로 통일)
- 설계 4: "판정 15개로 학습한 작은 모델" → "판정 15개로 미세조정한 ModernBERT-large(쌍대 선택, 우연 50%)"
- 설계 2: "약 200건(정규근사로 계산한 값)" → "[계산] 논문 값이 아니라 직접 계산한 값, 정확히는 약 194건"
- Inside Jokes: "[초록만, 검색 요약 기준]" → "[원문 확인]"

### research/humor_theory.md (2건)
- Zhang: "상위 10개 사람 캡션 대비 승률: Claude-3-Opus 54.4%, GPT-4o 44.5%" → "GPT-4 Turbo 판정 기준"을 밝히고 사람 평가(전문가 1.6%, 군중 35.4%, 본문 34%)와 GPT-4o가 사람 평가 대상이 아니었다는 점을 나란히 적음
- Zhang: "PPO는 보상만 올리고 실제 웃김은 그대로 (reward hacking) … DPO가 가장 유망" → "보상 0.0057→0.2587 동안 중앙값 대비 승률 24.73%→4.95%로 하락(분포 밖 생성으로 추정) … DPO만 Best Pick에서 유의한 개선"

### research/related_work.md (2건)
- MemeQA: "MemeQA (2025) ACL: 밈 이해를 시각·상식·문화 지식으로 분리" → "Nguyen et al. (2025) MemeQA, ACL 2025 (pp. 18926–18946): 밈 이해를 7개 인지 측면으로 평가"
- CHI 2027 Posters: "2027-01-21로 나옴 (검색 요약으로만 확인)" → "2027-01-21(AoE)로 나옴"

### process/insights.md (3건)
- #21: "다른 연구도 약 55% … 작은 모델 … 우리 46%는 … 이 범위 아래쪽" → "o4-mini few-shot 약 55%, ModernBERT-large(약 4억 파라미터) 미세조정 69%/76%, 쌍대 선택(우연 50%)과 통과/탈락 일치율이라 직접 비교할 수 없고 κ로 봐야 함"
- #26: "농담 자체 7~17%, 평가자 23~39%, 평가자×농담 약 35%" → "연구 1~4: 농담 7~17%, 평가자 23~39% / 연구 5: 평가자 20%, 농담 13%, 평가자×농담 35%"
- #23: "비교 약 200건 필요" → "비교 약 200건 필요 ([계산] 직접 계산한 값, 정규근사로 약 194건)"

### reports/짤 제목 유머 개선안.md (15건)
- 표 3번 Greszki: "문항 응답시간이 중앙값의 30~50% 미만" → "중앙값보다 30~50% 이상 빠름, 즉 중앙값의 70%·60%·50% 미만"
- 표 4번 Tanczos: "KL-LUCB의 절감 효과는 합성 시뮬레이션에서만 보고" → "절감 수치(20~30%)는 합성 시뮬레이션에서만, 실제 New Yorker 데이터는 부트스트랩 재표집으로 '뚜렷한 개선'만, 비교 대상은 sub-Gaussian 계열 bound, arXiv 프리프린트"
- Multilingual Hivemind: "[미검증]" → 표시 삭제, "오픈웨이트 모델 23개, 13개 언어" 추가
- KoNeoBench: "한국어 신조어 오용을 다루는 벤치마크 [미검증]" → "신조어 이해(구성 요소 복원, 의미 범주 구분, 정의 생성) 벤치마크, Lee et al. 2026, 신조어 1,785개"
- Hossain·Castro: "선별·훈련된 평가자의 유머 평정 일치도 α 0.57~0.64" → "Hossain(NAACL 2019) 자격 심사 소표본 0.57~0.64, 데이터셋 전체 α=0.20, Castro는 인터넷 자원 평가자 α=0.5710, 본 데이터는 0.2 수준 예상"
- Looyestyn: "데이터 품질을 다룬 연구는 2편뿐이고 결과도 엇갈렸습니다" → "데이터 품질(정확도·정답 수)을 결과로 잰 연구는 소수였습니다" (편수는 확인되지 않아 뺌)
- Oliveira: "개인화 피드백이 입소문 모집 도구 역할 … [미검증] (Oliveira et al. 2017)" → "끝 화면의 개인 성과와 사회적 비교가 참여를 끌어낸다는 결과 (Li, Gajos, Reinecke 2018)"
- W컨셉: "모든 단계 이탈률이 3% 미만이었으며" → "첫 단계(테스트 시작) 이탈률은 3.29%였고"
- Rosenbusch & Visser: "binary 정확도 0.70~0.76을 만든 핵심 predictor" → "최고 모델의 binary 정확도 0.70~0.76(예측 변수 조합에 따라 0.64~0.76)"
- Persona Effect: "페르소나 프롬프트의 이득도 평균 약 1%" → "작지만 유의한 개선, EPIC 기준 약 1%, 페르소나 변수는 주석 분산의 10% 미만 설명"
- Who Laughs with Whom?: "전체 사용자 점수와 LLM 판정의 상관 … 음수, LLM은 … 사람보다 높게 평가" → "전체 사용자와 각 LLM의 BTL 선호 요인 가중치 간 Pearson 상관 … 약한 음의 상관, 사용자 군집과 비교하면 LLM이 긴 응답·어휘 다양성·슬랭을 더 높게 평가"
- 2502.20356: "이미지 설명 같은 LLM 생성 feature로 73%→76%" → "o1-preview 유머 설명으로 73%→76%, 더 나은 이미지 설명으로 70%→73%"
- HumorDB: "VLM과 대형 vision backbone이 72~79%" → "미세조정 LLaVA 79%, GPT-4o 75%, Gemini-Flash 73%, ViTG-14 72% 등 일부 모델만, 대부분의 backbone은 56~64%"
- 2407.07176: "frozen CLIP ViT-B/16이 강한 backbone이었다는 결과를 근거로 … 선형 probe가 맞습니다" → "OpenCLIP ViT-B/16·ViT-L/14 미세조정 결과, frozen CLIP 선형 probe의 직접 근거는 아님 … 평가해 볼 만합니다"
- Who Annotates in NLP?: "ACL 논문들이 자주 누락하는 평가자 수·모집 경로·보상·일치도" → "NLP 논문들이 자주 누락하는 훈련, 언어 능력, 보상, 인구통계, 판정 조정, 일치도 값 (Kunilovskaya et al.)"
- (Zhang NYCC 개선안 행: 이 문서에는 고칠 문장이 없어 PPO 정점과 DPO/BoN 구분은 reading_list.md 카드 6에 반영)

### reports/재미란 무엇인가.md (14건)
- 김윤경 2017: "한국 코미디 담화 연구가 반복해 확인한 '구조 만들기→급소 찌르기' (김윤경 2017; 조국현 2015)" → "한국 코미디 담화 연구가 제시한 … (조국현 2015)" (뒤의 아재개그 근거 인용은 그대로 둠)
- Shaib slop: "Northeastern Khoury 기사, α 0.34~0.45 [미검증]" → "Shaib et al. 2025 논문, 주제 단위 α(MASI) 0.34~0.45, 이진 판정 Cohen κ −0.15~0.29"
- arXiv 2510.13939: "전문가 선호가 사람 글 82.7%에서 AI 글 62%로 뒤집힘 [미검증]" → "MFA 독자 기준 프롬프트 조건 충실도 OR=0.16(사람 선호), 파인튜닝 뒤 충실도 OR=8.16·품질 OR=1.87(AI 선호), 제목·저자(Chakrabarty, Ginsburg, Dhillon)와 프리프린트 표시"
- Goree: "PIAA 연구 [미검증] (Goree et al., AAAI)" → "(Goree, Khoo, Crandall 2023, AAAI)", 표시 삭제
- 몰입 메타요인: "몰입 연구는 … 통합하자고 제안합니다 (PMC9022035)" → "통합하자는 제안이 있습니다 (Engeser 2021, Peifer et al. 2022에서 재인용)"
- Berlyne interestingness: 출처가 Marin et al. 2016뿐 → "Berlyne 1971, Silvia & Kashdan 2009에서 재인용"을 붙이고 Marin 2016은 Wundt 역U 재현 실패 문장에만 남김
- Dukes 2024: "다국가 대규모 연구는 흥미를 대처 가능성과 목표 관련성으로 가장 잘 설명 (unige.ch PDF)" → "4개 연구, 총 993명, 단순 자극에는 2평가 모형, 실제 흥미에는 더 복잡한 모형, 흥미가 한 종류가 아닐 수 있음 (Scientific Reports DOI)"
- Andersen 2023: 링크 "PMC10656941(Kiverstein & Miller 2023)" → "doi.org/10.1037/rev0000369, Psychological Review 130(2), 462–479"
- 비대면수업 재미 척도: "대학생 249명 요인분석" → "예비조사(대학생 249명)와 본조사(대학생 450명) 요인분석"
- 한민·한성열 2007: "'통제된 무질서'" → "'약속된 무질서'"
- 박인성 2022: "특정 방송 시청자만 알아듣는 '내수용 드립'이 늘면서" → "남초 커뮤니티(디시인사이드)를 대상으로 밈이 구분짓기와 소속감의 표지로 쓰이며" (작은따옴표 인용 삭제)
- Behav. Sci. 2025: "한국 참가자가 HSQ 네 하위척도 모두 미국 참가자보다 낮았다" → "한국어 L1 집단(미국 내 한국인 유학생 32명)이 영어 L1 집단(56명)보다 친화적·자기고양적 유머에서 낮았고 자기패배적·공격적은 두 집단 모두 낮음 (Berrios, Hu, Vaid 2025)"
- KIPS ACK 2025: "짤방 이미지 16,282장으로 유머를 탐지한 학회 발표" → "한국어 밈 이미지 16,282장 수집(라벨 10,590장), 부정적(유해) 밈 탐지 (성아영, 박은일)"
- Doshi & Hauser: "유사도 10.7% 증가라는 수치는 보도자료 기준 [미검증] (UCL News)" → "AI 아이디어 1개 조건의 유사도 증가분이 사람만 쓴 이야기들의 유사도 범위의 10.7%(5개 조건 8.9%), 출처 PMC 원문"

### 반영하지 않은 것
- "확인됨" 표의 부가 메모(Jentzsch [초록만]→WASSA, Wang et al. "남성 93%" [미검증], ISER WP 28 [미검증], Gorenz & Schwarz "약 70%" [미검증], Sutton-Smith [미검증], Lazzaro 링크 교체, 저자·연도 추가 권고 등)는 이번 범위(일부 틀림 36건과 요약 8번의 표시 해제)에 들지 않아 그대로 두었습니다
