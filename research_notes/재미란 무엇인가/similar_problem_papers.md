# 문제의식이 비슷한 선행연구: 암묵지·취향, AI 유머 비판, 공동창작, 주관성과 공통성

> 우리 프로젝트의 문제 정의: "AI 결과물은 짜치다(뻔하고 AI 티가 난다). 감 있는 사람의 감(암묵지)을 데이터로 만들면 AI가 진짜 웃긴 걸 만들 수 있을까? 재미는 암묵지라 짧은 규칙으로는 안 잡힌다. 유머는 주관적이면서 공통적이다."
> 지금까지 나온 결과: (1) 규칙 기반 프롬프팅은 실패했다. (2) AI는 테이스트메이커 한 명의 판단을 우연 수준으로만 맞힌다. (3) AI 출력은 서로 비슷해진다. (4) 사람들은 바로 이해되고 사진에 맞는 캡션을 고른다.
> 표기: [검증됨]은 초록이나 1차 출처 페이지를 직접 확인한 것이다. [미검증]은 2차 출처(보도, 요약 사이트)나 검색 스니펫에만 근거한 것이다. 수치를 쓰기 전에는 원문을 다시 확인해야 한다.

## Q1. 암묵지와 취향, 그리고 AI의 짜침(slop, 균질화)

### Takeaway
"AI 결과물이 뻔하다"는 직관은 이미 정량적으로 연구된 주제다. 연구 결과는 세 갈래로 정리된다. 첫째, AI는 개인 결과물의 질을 올리지만 집단 전체의 다양성을 줄인다(Doshi & Hauser). 둘째, 모델이 달라도 LLM끼리는 서로 비슷하다(Wenger & Kenett). 셋째, slop은 정의하기 어렵고 전문가끼리도 판단 일치도가 낮은 암묵적 개념이다(Shaib et al.). 암묵지 문제는 Polanyi와 Autor의 "Polanyi's paradox"라는 이름으로 오래 논의되어 왔다. "규칙 대신 데이터에서 배운다"는 ML의 답이 충분한지는 아직 논쟁 중이다.

### Cited Findings
- **Doshi & Hauser (2024), "Generative AI enhances individual creativity but reduces the collective diversity of novel content", *Science Advances* 10, eadn5290** [검증됨: 초록/PubMed]
  - 질문: AI 아이디어가 창작물의 창의성과 다양성에 어떤 영향을 주는가?
  - 방법: 온라인 실험에서 일부 작가에게 LLM이 만든 이야기 아이디어를 주었다. 293편을 평가자가 채점했다. — [PubMed](https://pubmed.ncbi.nlm.nih.gov/38996021/), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532)
  - 결과: AI 아이디어를 받은 이야기가 더 창의적이고, 잘 쓰였고, 재미있다고 평가되었다. 효과는 원래 덜 창의적인 작가에게서 가장 컸다. 반면 AI를 쓴 이야기들은 서로 더 비슷했다. UCL 보도는 유사도가 10.7% 증가했다고 전한다[미검증: 보도자료 수치]. — [PubMed](https://pubmed.ncbi.nlm.nih.gov/38996021/), [UCL News](https://www.ucl.ac.uk/news/2024/jul/ai-boosts-individual-creativity-expense-less-varied-content)
  - 우리와의 연결: 우리 발견 (3) "AI 출력이 수렴한다"를 이야기 창작 맥락에서 실험으로 확인한 대표 논문이다. "개인 단위로는 더 낫지만 집단 단위로는 뻔하다"는 구도는 "짜치다"를 정의하는 틀로 그대로 쓸 수 있다.
  - 가져올 것: 캡션 집합의 임베딩 유사도를 "균질화 지표"로 쓰고, 사람 집단의 유사도와 나란히 보고한다.
- **Wenger & Kenett (2025), "We're Different, We're the Same: Creative Homogeneity Across LLMs"** (arXiv 2501.19361, 이후 *PNAS Nexus*에 "Large language models are homogeneously creative"로 출판되었다고 보도됨 [미검증: 저널판 미확인])
  - 방법: 표준 창의성 검사(발산적 사고 과제 등)를 사람(Prolific)과 여러 LLM에 실시하고, 응답 집단의 다양성을 비교했다. — [arXiv](https://arxiv.org/abs/2501.19361v1)
  - 결과: LLM 응답끼리의 유사도가 사람 응답끼리의 유사도보다 훨씬 높았다. 응답 구조 등을 통제해도 같았다. 응답 하나만 놓고 보면 LLM이 평균적인 사람만큼, 또는 그보다 더 창의적으로 평가되었다. 시스템 프롬프트로 창의성을 독려하면 LLM 간 변동성이 조금 늘지만 여전히 사람보다 작았다. — [arXiv HTML](https://arxiv.org/html/2501.19361v1), [Duke Pratt](https://pratt.duke.edu/news/ai-vs-human-creativity/)
  - 우리와의 연결: 모델을 바꾸거나 프롬프트를 고쳐서는 수렴을 깨기 어렵다는 근거다. 우리 하네스 실험(v6 basic, harness, harness+knowledge)의 수렴 결과와 직접 비교할 수 있다.
- **Anderson, Shah & Kreminski (2024), "Homogenization Effects of Large Language Models on Human Creative Ideation", ACM C&C '24** [검증됨: arXiv 초록]
  - 방법: 참가자 36명에게 Torrance 검사 기반 발산 과제 4개를 주고, ChatGPT 조건과 비AI 창의성 지원 도구 조건을 비교했다. — [arXiv](https://arxiv.org/abs/2402.01536v2)
  - 결과: LLM은 유창성과 유연성을 높이지만, 집단 수준에서 아이디어를 균질화한다. 이들은 "inferential distance"(도구 출력을 최종 창작물로 잇는 데 드는 해석 노동)를 메커니즘으로 제안했다. 모델이 비슷한 맥락에서 주로 무엇을 제안하는지 사용자에게 보여주면 균질화를 줄일 수 있다는 가능성도 제시했다. — [arXiv](https://arxiv.org/abs/2402.01536v2), [C&C PDF](https://mkremins.github.io/publications/Homogenization_C&C2024.pdf)
  - 가져올 것: 개인 내 균질화(한 사람이 비슷한 아이디어에 갇힘)와 집단 간 균질화(여러 사람이 같은 아이디어로 수렴)를 나누는 분석. AI가 흔히 내는 캡션 목록을 생성 단계에서 미리 보여주고 "이것은 피하라"고 하는 negative exemplar 전략.
- **Shaib, Chakrabarty, Garcia-Olano & Wallace (2025), "Measuring AI 'Slop' in Text"** (arXiv 2509.19163) [검증됨: arXiv 초록. 세부 수치는 미검증]
  - 질문: 많이 쓰이는 말인 "AI slop"을 정의하고 측정할 수 있는가? 저자들은 합의된 정의도, 측정법도 없다고 본다. — [arXiv](https://arxiv.org/html/2509.19163v1)
  - 방법: 전문가 인터뷰로 slop의 분류 체계(taxonomy)를 만들었다. 요약 사이트에 따르면 NLP, 글쓰기, 언어학, 철학 분야 전문가 19명이다[미검증]. 반복, 템플릿성 같은 차원은 압축률 같은 자동 지표에 대응시켰다. 전문 교정자가 뉴스와 QA 텍스트에서 span 단위로 slop을 표시했다. — [Moonlight 리뷰](https://www.themoonlight.io/review/measuring-ai-slop-in-text)[미검증]
  - 결과: 주석자 간 일치도가 Krippendorff α 0.34~0.45로 낮았다고 한다[미검증]. slop은 "AI가 썼는가" 탐지와 다른 문제로, 사람이 쓴 글에도 적용할 수 있다. — [Northeastern Khoury](https://www.khoury.northeastern.edu/?p=58466)
  - 우리와의 연결: "짜치다"를 학술적으로 다룬 가장 가까운 사례다. 전문가도 slop을 일관되게 짚지 못한다는 점은 "감은 암묵지"라는 우리 주장을 뒷받침한다.
  - 가져올 것: "짜침"의 하위 차원(뻔함, 템플릿성, 과잉 설명, 사진과 무관함 등)을 인터뷰로 뽑아 taxonomy를 만들고, span이나 캡션 단위로 주석을 다는 방법.
- **Polanyi's paradox (Polanyi 1966; Autor 2014)**: "We know more than we can tell." Autor는 완전하고 명시적인 기술(specification)이 없으면 과업을 프로그래밍하기 어렵다고 보았고, ML은 규칙 대신 데이터에서 암묵적 규칙을 배우는 방식으로 이 문제를 돌아간다고 정리된다. — [Wikipedia: Polanyi's paradox](https://en.wikipedia.org/wiki/Polanyi%27s_paradox), [MIT Economics](https://economics.mit.edu/research/publications/tacit-knowledge-and-future-work-debate)
  - CACM 칼럼은 "Polanyi's revenge"라는 반론을 편다. 데이터 학습만으로는 부족하고, 학습과 명시적 지식을 원칙적으로 결합하는 방법은 아직 열린 문제라는 주장이다. — [CACM](https://cacm.acm.org/?p=115693)
  - 2026년 arXiv 논문은 암묵지가 암묵적인 이유를 "적어야 할 것이 많아서"가 아니라 "변수들이 연속적으로 결합되어 있어서"라고 주장한다[미검증: 동료심사 여부 미확인]. — [arXiv 2603.15238](https://arxiv.org/pdf/2603.15238)
  - 우리와의 연결: "짧은 규칙으로는 재미를 못 잡는다"(우리 발견 1)는 Polanyi's paradox의 유머 버전이다. "규칙으로 안 되면 데이터로 배우면 되는가"라는 질문도 Autor 이후 논쟁 구도와 같다.

### Inferences
- 우리 발견 (3) 수렴은 이미 여러 논문이 재현한 강한 현상이다. 따라서 우리 기여는 "수렴이 있다"가 아니라 "이미지 캡션 유머에서도 그렇고, harness나 지식 주입으로도 잘 깨지지 않는다"는 점에 두는 것이 정확하다.
- Shaib et al.의 낮은 주석자 일치도와 우리 발견 (2)(한 테이스트메이커 예측이 우연 수준)는 같은 현상의 두 면으로 보인다. 감은 사람끼리도 명시적으로 합의하기 어렵다.

### Gaps
- Doshi & Hauser의 유사도 측정 방식(임베딩 종류)은 원문을 확인하지 못했다.
- Shaib et al.의 전문가 수, α 값, slop 비율(약 35%라는 보도)은 2차 출처뿐이다.
- 추천 시스템의 "taste" 모델링이나 큐레이터 암묵지를 다룬 논문은 이번 검색에서 따로 찾지 못했다. 시각 미학 쪽 개인화(PIAA)는 Q4에 정리했다.

## Q2. "AI가 웃길 수 있나?"에 비판적으로 접근한 연구

### Takeaway
결과가 둘로 갈린다. 전문가(코미디언)나 정밀 분석에서는 "뻔하고, 반복되고, 개성이 없다"는 결론이 나온다(Mirowski, Jentzsch). 일반인 블라인드 평가에서는 "사람만큼 또는 더 웃기다"는 결론이 나온다(Gorenz & Schwarz). 누가 평가하고 무엇과 비교하느냐에 따라 결론이 뒤집힌다. 이 점이 "유머는 주관적이면서 공통적"이라는 우리 틀과 정확히 맞물린다.

### Cited Findings
- **Mirowski, Love, Mathewson & Mohamed (2024), "A Robot Walks into a Bar: Can Language Models Serve as Creativity Support Tools for Comedy?", FAccT '24** (DOI 10.1145/3630106.3658993) [검증됨: arXiv/DeepMind 페이지]
  - 방법: AI를 쓰는 프로 코미디언 20명을 대상으로 3시간짜리 워크숍을 열었다(2023 Edinburgh Fringe와 온라인). LLM으로 코미디를 쓰는 세션, Creativity Support Index 설문, 포커스 그룹으로 구성했다. — [arXiv](https://arxiv.org/abs/2405.20956?context=cs), [DeepMind](https://deepmind.google/research/publications/a-robot-walks-into-a-bar-can-language-models-serve-as-creativity-support-tools-for-comedy-an-evaluation-of-llms-humour-alignment-with-comedians/)
  - 결과: LLM 출력은 고정관념적이고 밋밋하며 개인의 목소리가 없었다. 한 참가자는 "1950년대 크루즈 쇼 코미디"에 비유했다. 맥락 인식, 개인 경험, 놀라움이 부족했다. 안전 튜닝이 "punching up"(권력을 향한 풍자)과 소수자 관점을 검열한다는 비판도 나왔다. 반면 루틴의 기본 구조를 잡는 데는 쓸모가 있다고 했다. 대안으로는 커뮤니티 기반 정렬(community-based value alignment)과 데이터 소유권을 제안했다. — [arXiv HTML](https://arxiv.org/html/2405.20956v2)
  - 우리와의 연결: "AI 유머는 짜치다"라는 우리 출발점을 전문가 목소리로 확인한 논문이다. 우리 문제 정의의 가장 직접적인 선행연구다.
  - 가져올 것: 정량 평가에 더해 전문가(감 있는 사람) 인터뷰나 포커스 그룹을 넣는다. Creativity Support Index를 설문 도구로 쓴다.
- **Jentzsch & Kersting (2023), "ChatGPT is fun, but it is not funny! Humor is still challenging Large Language Models", WASSA 2023 (ACL 워크숍)** [검증됨: ACL Anthology]
  - 방법: GPT-3.5에 "좋은 농담 아는 거 있어?"를 반복해서 물어 농담 1,008개를 모았다. 설명 능력과 탐지 능력도 시험했다. — [ACL Anthology](https://aclanthology.org/2023.wassa-1.29), [arXiv](https://arxiv.org/abs/2306.04563v1)
  - 결과: 1,008개 중 90% 이상이 같은 농담 25개였고, 나머지는 그 변형이었다. 하드코딩된 것은 아니지만 새로 만들어진 것도 대부분 아니었다. 모델은 농담이 아닌 것에도 그럴듯한 설명을 지어냈다. — [arXiv PDF](https://arxiv.org/pdf/2306.04563.pdf)
  - 우리와의 연결: 수렴(우리 발견 3)의 가장 극단적인 사례다. 단, GPT-3.5 기준이라 최신 모델에서는 정도가 다를 수 있다.
  - 가져올 것: 같은 사진에 N번 생성한 뒤 고유 캡션 비율(distinct-n, 중복률)을 보고하는 간단한 지표.
- **Gorenz & Schwarz (2024), "How funny is ChatGPT? A comparison of human- and A.I.-produced jokes", *PLOS ONE*** (DOI 10.1371/journal.pone.0305364) [미검증: 원문 미확인, 보도 기반]
  - 방법: 연구 1에서는 같은 과제에 대한 ChatGPT 3.5와 일반인의 농담을 블라인드로 평가했다. 연구 2에서는 ChatGPT가 쓴 풍자 헤드라인과 The Onion의 실제 헤드라인을 비교했다. — [USC Today](https://today.usc.edu/ai-jokes-chatgpt-humor-study/)
  - 결과: 참가자의 약 70%가 ChatGPT 농담을 더 웃기다고 평가했고, 약 25%는 사람 쪽을 골랐다. Onion 헤드라인과 비교했을 때는 차이가 없었다. 저자들은 코미디 작가에게 고용상 위협이 될 수 있다고 해석했다. — [PsyPost](https://www.psypost.org/ai-outshines-humans-in-humor-study-finds-chatgpt-is-as-funny-as-the-onion/), [TechXplore](https://techxplore.com/news/2024-07-youre-funny-chatgpt-funnier.pdf)
  - 우리와의 연결: 비교 대상이 프로가 아닌 일반인이고 평가자도 일반인이다. 우리 발견 (4) "바로 이해되는 캡션 선호"와 연결해 보면, 일반 대중이 AI 유머를 낮게 보지 않는 이유가 AI 출력이 무난하고 즉시 이해된다는 점일 수 있다(추론).
  - 가져올 것: 누가 썼는지 맞히기(AI/사람)와 재미 평가를 분리하는 설계. 우리 사이트의 "누가 썼을까" 게임과 같은 구조다.
- **Tikhonov & Shtykovskiy (2024), "Humor Mechanics: Advancing Humor Generation with Multistep Reasoning", ICCC 2024** [검증됨: arXiv 초록]
  - 방법: 농담 데이터셋에서 "humor policy"를 추론하고, 시드 주제에서 연상을 브레인스토밍한 뒤 다단계로 one-liner를 생성했다. 사람 농담, zero-shot GPT-4와 비교해 사람이 평가했다. 새로움(기억된 농담 재생산 여부)도 측정했다. — [arXiv](https://arxiv.org/abs/2405.07280)
  - 결과: 저자 측 정보에 따르면 생성 농담이 업보트를 받은 Reddit 농담 baseline보다 더 웃기다고 평가되었다[미검증: 수치 미확인]. 코드와 사람 평가 데이터는 공개되어 있고(GitHub altsoph/humor-mechanics), 쌍대 비교 사이트 "Humor Arena"도 운영한다. — [arXiv HTML](https://arxiv.org/html/2405.07280v1), [Humor Arena](https://altsoph.substack.com/p/humor-arena)
  - 우리와의 연결: "규칙 대신 데이터에서 정책을 추론한다"는 접근이 우리 "감을 데이터로" 가설과 가장 비슷하다. 다만 이들의 정책은 집단 데이터에서 나오고, 우리는 한 명의 테이스트메이커를 다룬다.
  - 가져올 것: 연상 브레인스토밍 후 선택하는 다단계 파이프라인. novelty 검사.
- **Chakrabarty et al. (2024), "Art or Artifice? Large Language Models and the False Promise of Creativity", CHI '24** [검증됨: arXiv 초록]
  - 방법: Torrance 검사를 결과물 평가용으로 바꾼 TTCW(이진 테스트 14개)를 만들었다. 창작 전문가 10명이 프로 작가의 이야기와 LLM 이야기 48편을 평가했다. — [arXiv](https://arxiv.org/abs/2309.14556v3)
  - 결과: LLM 이야기가 통과한 TTCW 테스트는 프로 작품보다 3~10배 적었다(ChatGPT 9%, Claude 30%). LLM에게 평가를 맡겼을 때는 어떤 모델도 전문가 평가와 양의 상관을 보이지 않았다. — [arXiv HTML](https://arxiv.org/html/2309.14556v2)
  - 우리와의 연결: "LLM은 전문가의 판단을 재현하지 못한다"는 점이 우리 발견 (2)와 맞닿는다. 전문가끼리도 개별 테스트에서는 일치도가 중간 정도였고, 합산했을 때 높아졌다.

### Inferences
- 평가자가 전문가인가 일반인인가, 비교 대상이 프로인가 일반인인가에 따라 결론이 정반대가 된다. 따라서 우리 연구는 "누구의 감 기준으로 웃긴가"를 명시해야 한다. 테이스트메이커 기준과 일반 응답자 기준을 따로 보고하는 것이 이 분야 논쟁에 대한 좋은 위치 설정이 된다.
- 우리 발견 (4) 즉시 이해 선호와 Gorenz & Schwarz의 일반인 결과를 같이 보면, AI의 "무난함"이 대중 평가에서는 장점이 되고 전문가 평가에서는 짜침이 될 수 있다(가설).

### Gaps
- Gorenz & Schwarz 원문의 표본 수, 통계, 과제 프롬프트는 확인하지 못했다.
- Mirowski et al.의 CSI 점수 수치는 확인하지 못했다.

## Q3. 전문가의 감을 담는 공동창작 시스템, 그리고 perspectivism(불일치에서 배우기)

### Takeaway
소수의 사람 선호 데이터로 파인튜닝하면 유머 순위 판단이 전문가 수준까지 올라간다는 보고가 있다(Zhou et al. 2025). 특정 작가의 전작으로 파인튜닝하면 전문가조차 AI 글을 선호하게 된다는 보고도 있다(Chakrabarty & Dhillon). 반면 persona 프롬프트만으로는 효과가 작았다는 보고와 효과가 있었다는 보고가 엇갈린다. perspectivism은 "정답 하나로 합치지 말고 판단자별 관점을 그대로 데이터로 보존하라"는 방법론적 근거를 준다.

### Cited Findings
- **Zhou, Chen, Suresh, Narad, Rogers, Jain, Nowak, Mankoff & Zhang (2025), "Bridging the Creativity Understanding Gap: Small-Scale Human Alignment Enables Expert-Level Humor Ranking in LLMs"** (arXiv 2502.20356) [검증됨: arXiv 초록. 동료심사 여부 미확인]
  - 방법: New Yorker 캡션 콘테스트 유머 이해를 (a) 시각 이해, (b) 캡션 추론, (c) 사람 선호 정렬의 세 요소로 나누고, 각각을 개선했다(주석 보강, LLM 설명 생성, crowd 선호 파인튜닝). — [arXiv](https://arxiv.org/abs/2502.20356)
  - 결과: 캡션 순위 정확도가 기존 67%에서 82.4%로 올랐고, 저자들은 이를 세계적 전문가 수준이라고 주장한다. persona 프롬프트로 하위집단 선호를 흉내 내려는 시도는 효과가 미미했고, crowd 선호 파인튜닝은 매우 효과적이었다. 결론은 "특정 하위집단이나 개인에 대한 정렬로 창의적 판단의 한계를 풀 수 있다"이다. — [arXiv](https://arxiv.org/abs/2502.20356)
  - 우리와의 연결: 우리 발견 (2)(프롬프트 기반 AI는 테이스트메이커 판단을 우연 수준으로만 맞힘)에 대한 가장 직접적인 반대 증거다. 프롬프트가 아니라 선호 데이터로 학습해야 한다는 함의가 있다. 사진 기반 캡션 유머라는 점도 우리 과제와 같다.
  - 가져올 것: 유머 판단을 시각 이해, 사진-캡션 연결 추론, 선호 정렬로 분해하는 진단 틀. 어느 단계에서 실패하는지 따로 측정할 수 있다.
- **Zhang et al. (2024), "Humor in AI: Massive Scale Crowd-Sourced Preferences and Benchmarks for Cartoon Captioning", NeurIPS 2024 (Datasets & Benchmarks로 보임 [미검증])** — New Yorker 콘테스트에서 나온 2억 5천만 건 이상의 사람 평가를 담은 선호 데이터셋이다. RLHF와 DPO 같은 파인튜닝 방법이 창작 과제에서는 한계가 있다고 보고한다. GPT-4 기반 평가 지표도 제안한다. — [arXiv](https://arxiv.org/abs/2406.10522v2)
  - GPT-4와 Claude 캡션이 상위 사람 캡션보다 아래였다는 구체 수치는 확인하지 못했다(Gaps 참고).
- **Hessel et al. (2023), "Do Androids Laugh at Electric Sheep? Humor 'Understanding' Benchmarks from The New Yorker Caption Contest", ACL 2023 Best Paper** — 과제 세 개(매칭, 우승 캡션 고르기, 설명)를 만들었다. 5-shot GPT-4 설명보다 사람 설명이 2/3 이상 선호되었다. — [ar5iv](https://ar5iv.labs.arxiv.org/html/2209.06293), [Cornell News](https://news.cornell.edu/index%2ephp/node/326829)
- **Chakrabarty & Dhillon, "Can Good Writing Be Generative?" (CHI 2026 예정으로 보도)** 및 관련 프리프린트 **"Readers Prefer Outputs of AI Trained on Copyrighted Books over Expert Human Writers"** (arXiv 2510.13939) [미검증: 검색 스니펫과 UMich 보도 기반]
  - 방법: MFA급 전문 작가 28명과 LLM이 유명 작가의 문체를 모방했다. 전문가 판정자 28명과 일반 판정자 131명이 블라인드 쌍대 비교를 했다. 조건은 in-context 프롬프팅과 작가 전작 파인튜닝 두 가지였다. — [arXiv](https://arxiv.org/abs/2510.13939v4), [UMich](https://si.umich.edu/about-umsi/news/when-ai-learns-authors-voice-even-experts-prefer-it)
  - 결과: 프롬프팅 조건에서는 전문가가 사람 글을 82.7% 선호했다. 파인튜닝 후에는 AI 글을 62% 선호하는 것으로 뒤집혔다. 전문가와 일반인의 선호는 프롬프팅 조건에서부터 갈렸다.
  - 우리와의 연결: "감을 데이터로 구체화하면 AI가 해낼 수 있나?"라는 질문에 대해, 프롬프팅이 아니라 개인 코퍼스로 파인튜닝하면 가능할 수 있다는 강한 시사점을 준다. 우리 규칙 프롬프팅 실패(발견 1)와도 맞는다.
- **Murakami, Kamigaito, Takamura & Okumura (2026), "Who Laughs with Whom? Disentangling Influential Factors in Humor Preferences across User Clusters and LLMs", EMNLP 2026 Main** (arXiv 2601.03103) [검증됨: arXiv 초록]
  - 방법: 일본 오오기리(大喜利, 제시어에 재치 있게 답하는 게임) 사용자 투표 로그로 사용자를 군집화했다. 군집별로 해석 가능한 선호 요인의 가중치를 Bradley-Terry-Luce 모델로 추정하고, LLM의 쌍대 선택과 비교했다. — [arXiv](https://arxiv.org/abs/2601.03103)
  - 결과: 사용자 군집마다 유머 선호 패턴이 뚜렷이 달랐다. LLM 판단은 특정 군집과 닮았다. persona 프롬프팅으로 LLM 선호를 특정 군집 쪽으로 이동시킬 수 있었다.
  - 상충: Zhou et al.(2025)은 persona 프롬프트의 효과가 미미했다고 보고했다. 과제(캡션 순위 vs 쌍대 선택)와 측정 방식이 달라서일 수 있다.
  - 우리와의 연결: 오오기리는 사진이나 제시어에 한 줄로 답하는 형식이라 우리 캡션 과제와 구조가 매우 비슷하다. "주관적이면서 공통적"을 군집 구조(공통 요인 + 군집별 가중치)로 모델링한 사례다.
  - 가져올 것: 응답자 평가 데이터를 BTL 모델과 군집화로 분석한다. 테이스트메이커가 어느 군집과 가까운지, LLM이 어느 군집과 닮았는지 본다.
- **Cabitza, Campagner & Basile (2023), "Toward a Perspectivist Turn in Ground Truthing for Predictive Computing", AAAI 37(6)** [검증됨: AAAI 페이지]
  - 주장: 여러 주석자의 라벨을 다수결로 하나의 정답으로 합치는 관행은 문제가 있다. 불일치를 지우지 말고 보존하는 perspectivism을 제안하며, 약한 형태(여러 라벨 수집)와 강한 형태(관점별 모델링)를 구분한다. — [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/25840), [arXiv](https://arxiv.org/abs/2109.04270v3)
  - 우리와의 연결: "평균적으로 웃긴 것"과 "테이스트메이커에게 웃긴 것"을 다른 타깃으로 보는 우리 설계를 이론적으로 정당화해 준다.
- 유머 판단의 주석자 일치도는 원래 낮다. 한 2025년 워크숍 데이터셋에서 주석자 쌍의 Cohen's κ는 약 0.26("fair")이었다. — [ACL BSNLP 2025](https://preview.aclanthology.org/acl25-workshop-ingestion/2025.bsnlp-1.2.pdf) [미검증: 스니펫]
- 2026년 "Cards Against LLMs" 벤치마크는 LLM과 사람의 유머 판단 정확도가 그리 높지 않으며, 위치 편향과 내용 편향이 LLM끼리의 일치를 부분적으로 설명한다고 보고한다. — [arXiv 2604.08757](https://arxiv.org/pdf/2604.08757) [미검증]

### Inferences
- 문헌을 종합하면 "프롬프트(규칙, persona)로는 개인의 감을 잘 옮기지 못하고, 선호 데이터 학습(파인튜닝, 정렬)은 효과가 크다"는 패턴이 보인다. 우리 발견 (1)과 (2)가 이와 일치한다. 그렇다면 다음 단계는 테이스트메이커의 쌍대 비교 데이터를 모아 few-shot 보상 모델이나 파인튜닝을 시험하는 것이다.
- 우리 데이터 규모(테이스트메이커 1명, 수백 건 수준)에서 파인튜닝이 통할지는 별개 문제다. Zhou et al.은 crowd 규모 데이터, Chakrabarty & Dhillon은 작가 전작 전체를 썼다.

### Gaps
- Zhang et al. (2024)에서 LLM 생성 캡션과 사람 상위 캡션의 비교 수치는 확인하지 못했다.
- 코미디언과 LLM의 장기 공동창작 현장 연구(Mirowski 외)는 이번 검색에서 더 찾지 못했다.
- 개인 1명의 유머 취향을 few-shot으로 학습한 연구는 직접 찾지 못했다. 시각 미학의 PIAA(Q4)가 가장 가까운 유사 사례다.

## Q4. 유머·미학의 "주관적이면서 공통적"인 성질

### Takeaway
Vessel et al.(2018)은 공유되는 취향의 정도가 영역마다 다르다는 것을 보였다. 자연 경관이나 얼굴처럼 생물학적으로 중요한 영역에서는 사람들의 취향이 많이 겹치고, 건축이나 예술 같은 문화적 산물에서는 거의 겹치지 않는다. 유머 캡션은 문화적 산물이라 개인차가 클 것으로 예상된다. 다만 "즉시 이해되고 사진에 맞는다"는 공통 요소(우리 발견 4)는 지각과 인지에 기반한 공통 층으로 해석할 수 있다. 개인화 미학 평가(PIAA)는 "공통 모델 + 개인 보정" 구조를 기술적으로 구현해 왔다.

### Cited Findings
- **Vessel, Maurer, Denker & Starr (2018), "Stronger shared taste for natural aesthetic domains than for artifacts of human culture", *Cognition* 179, 121–131** (요청에 PNAS로 되어 있었으나 실제 게재지는 *Cognition*) [검증됨: 서지 정보, MPI 보도]
  - 방법: 참가자가 얼굴, 자연 경관, 건축 외관, 예술작품 이미지를 평가했다. 개인 간 일치도(평균 상관, "shared taste")를 계산했다.
  - 결과: 자연 경관과 얼굴에서는 일치도가 높았다. 건축과 예술작품에서는 공유되는 취향이 매우 적어서, 한 사람의 최애 작품이 다른 사람에게는 최하위일 수 있었다. 개인 내 신뢰도(같은 사람의 반복 평가 일관성)는 영역 간 차이가 없었다. 즉 취향의 개인차가 측정 잡음이 아니라 안정된 개인 특성이라는 뜻이다. — [MPI 뉴스](https://www.aesthetics.mpg.de/en/newsroom/news/news-article/article/beautiful-nature-controversial-art.html), [MPG PuRe](https://pure.mpg.de/pubman/item/item_2604469_2)
  - 우리와의 연결: "주관적이면서 공통적"을 정량화하는 방법(개인 간 일치도 vs 개인 내 일관성)을 그대로 빌릴 수 있다.
  - 가져올 것: (a) 응답자 간 평균 상관(MM, mean-minus-one 상관)으로 캡션 유머의 shared taste 정도를 계산한다. (b) 테이스트메이커의 재평가 일관성(test-retest)을 측정해 그의 감이 안정적인지 확인한다. (c) "AI가 테이스트메이커를 우연 수준으로 예측"이라는 결과를, 다른 사람이 그를 예측하는 정도(사람-사람 일치도)와 비교해 천장(ceiling)을 정한다.
- **개인화 미학 평가(PIAA)**: 사용자가 준 소수의 예시(이미지-점수 쌍)로 개인 취향을 학습하는 few-shot 또는 meta-learning 문제로 정식화된다. 일반 미학 모델(GIAA)에서 출발해 개인화하는 구조다. — [Yun & Choo, arXiv 2407.07176](https://arxiv.org/pdf/2407.07176)
  - Chen et al.(2025)은 기존 GIAA와 PIAA가 처음 보는 사용자에게 잘 일반화되지 않는다고 지적했다. 이미지당 사용자 수를 2명부터 최대치까지 샘플링해 학습하면 zero-shot PIAA가 20.9% 개선된다고 보고했다. — [arXiv 2502.20518](https://arxiv.org/html/2502.20518v1) [미검증: 세부 미확인]
  - Goree, Khoo & Crandall(AAAI)은 기존 ground truth와 few-shot 개인화 예측 모두 일부 사용자의 선호를 다른 사용자보다 훨씬 잘 대표한다는 것을 보였다. 이들은 이를 Kant의 무관심적 판단 개념과 페미니스트의 "객관적 기준" 비판에 연결했다. — [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/26395/26167) [미검증: 원문 미확인]
  - 우리와의 연결: "공통 감(평균) + 개인 감(편차)" 분해는 PIAA의 기본 구조다. Goree et al.은 평균 모델이 특정 사람(예: 테이스트메이커)을 체계적으로 덜 대표할 수 있다는 근거가 된다.

### Inferences
- 우리 캡션 데이터에서 공통 층(즉시 이해, 사진 적합성)은 Vessel의 "자연 영역"처럼 공유도가 높은 지각·인지 기반 요인으로 보인다. 테이스트메이커 고유의 감은 "예술 영역"처럼 공유도가 낮은 문화·개인 요인으로 보인다. 이 2층 구조는 가설이며, 응답자 간 일치도를 층별로 계산해 검증할 수 있다.
- AI가 우연 수준이라는 결과는 사람-사람 일치도 천장과 함께 보고해야 해석할 수 있다. 사람끼리도 그 테이스트메이커를 못 맞힌다면, 이것은 AI 실패가 아니라 개인 취향의 본질을 보여주는 결과가 된다.

### Gaps
- 유머 영역에 Vessel식 shared vs individual taste 분석을 직접 적용한 논문은 찾지 못했다(Murakami et al. 2026의 군집 분석이 가장 가깝다).
- Vessel et al.의 구체 상관 수치(영역별 MM 상관 값)는 원문을 확인하지 못했다.
