# 논문 프로젝트

ssh -p 10101 zzangdol@203.255.92.150

논문 작성을 위해 **데이터 전처리부터 모델 학습, 그리고 최종 추론**까지의 기술적 흐름을 **3단계(Phase)**로 나누어 상세히 정리해 드립니다.

이 내용은 논문의 **"III. Proposed Method (제안 시스템)"** 챕터의 핵심 뼈대가 됩니다.

**📋 전체 요약 비교표 (Summary Table)**
먼저, 전체 그림을 한눈에 볼 수 있도록 핵심 내용을 요약한 표입니다.

| **구분** | **Step 1: 이상 탐지 (Detector)** | **Step 2: 지식 베이스 구축 (Mapper)** | **Step 3: 조치 가이드 (Doctor)** |
| --- | --- | --- | --- |
| **사용 모델** | **LogBERT** (Transform er Encoder) | **BAAI/bge-m3** (Embedding Model) | **CodeLlama-70B** (LLM) |
| **역할** | 로그 시퀀스의 문맥을 파악하여 이상 징후 감지 | 소스 코드를 벡터화하여 검색 가능한 상태로 변환 | 에러 상황과 코드를 분석하여 해결책 생성 |
| **입력 데이터** | 로그 템플릿 시퀀스 (Log Template Sequence) | 소스 코드 파일 (Source Code Chunks) | [에러 로그 + 관련 소스 코드] 텍스트 |
| **전처리 방식** | **Log Parsing (Drain3)** + **Trace ID Grouping** | **Chunking** (함수/클래스 단위 분할) | **Prompt Engineering** (템플릿화) |
| **학습 방식** | **Self-Supervised Learning** (Masked Language Modeling) | **Pre-trained** (Inference only) | **In-Context Learning** (RAG 기반 추론) |
| **출력 (Output)** | Anomaly Score (정상/비정상 확률) | Embedding Vectors (1024-dim) | 자연어 조치 가이드 및 수정 코드 (Patch) |

**Phase 1. 로그 이상 탐지 모델 (Log Anomaly Detection)**
이 단계는 **"정상적인 로그의 흐름"**을 모델에게 학습시켜, 낯선 흐름이 나왔을 때 경보를 울리는 과정입니다.
**1. 데이터 전처리 (Data Preprocessing)**
로그 데이터는 비정형 텍스트이므로 숫자로 변환하는 과정이 매우 중요합니다.
1. **로그 파싱 (Log Parsing):** `Drain3` 등의 도구를 사용하여 로그에서 변수(IP, Timestamp)를 제거하고 고유한 **Log Template(Event ID)**으로 변환합니다.
    ◦ *Raw:* `2025-12-15 Error at node 1` $\rightarrow$ *Template:* `Error at node <*>` (ID: `E105`)
2. **세션 그룹화 (Session Grouping):** MSA 환경에서는 **Trace ID**를 기준으로 로그를 묶어 하나의 시퀀스(문장)로 만듭니다.
    ◦ *Input:* `[Trace_A: E1, E5, E10]`, `[Trace_B: E1, E5, E9]` ...
3. **토큰화 및 마스킹 (Tokenization & Masking):** 템플릿 ID를 숫자로 바꾸고, 학습을 위해 임의의 위치를 `[MASK]` 토큰으로 가립니다.
**2. 모델 학습 방식: Masked Language Modeling (MLM)**
LogBERT는 정답 레이블(이상/정상)이 필요 없는 **비지도 학습(Self-Supervised)**을 수행합니다.
• **학습 목표:** "주변 로그(`E1`, `E5`)를 보고 가려진 로그(`[MASK]`)가 무엇인지 맞춰봐."
• **손실 함수 (Loss Function):** Cross-Entropy Loss. 모델이 예측한 로그와 실제 로그가 다를수록 오차가 커지며 학습됩니다.
• **DGX 활용:** V100 GPU를 사용하여 대량의 로그 시퀀스를 병렬 연산합니다.
**3. 이상 판별 (Inference)**
실전에서는 마스킹 없이 시퀀스를 넣었을 때, 모델이 **"이 다음에 올 로그를 전혀 예측하지 못하면(확률이 낮으면)"** 이상으로 간주합니다.
**Phase 2. 소스 코드 벡터화 (Source Code Embedding)**
이 단계는 학습(Training)이라기보다 **인덱싱(Indexing)** 과정입니다. RAG를 위해 소스 코드를 검색 가능한 형태로 만듭니다.
**1. 데이터 전처리 (Source Code Preprocessing)**
소스 코드를 통째로 넣으면 검색 정확도가 떨어지므로 적절히 자릅니다.
1. **청킹 (Chunking):** 텍스트를 단순히 길이로 자르지 않고, `LangChain`의 **CodeSplitter**를 사용하여 **함수(Function)나 클래스(Class) 단위**로 의미 있게 자릅니다.
2. **메타데이터 부착:** 각 청크에 `파일 경로`, `모듈명`, `함수 이름`을 태그로 달아줍니다.
**2. 임베딩 생성 (Vector Generation)**
**BAAI/bge-m3** 모델을 사용하여 텍스트(코드)를 고차원 벡터(숫자 배열)로 변환합니다. 이 과정은 별도의 학습 없이 **Pre-trained 모델**을 그대로 사용합니다.
• *Input:* `def calculate_payment()...`
• *Output:* `[0.12, -0.59, 0.99, ...]` (벡터값)
**3. 벡터 DB 저장**
생성된 벡터를 `ChromaDB`나 `Faiss`에 저장합니다. 이때 **자동화 파이프라인(Jenkins)**이 코드가 변경될 때마다 이 과정을 반복 수행합니다.
**Phase 3. 조치 가이드 생성 (Root Cause Analysis with RAG)**
마지막으로, 탐지된 이상 로그와 관련 코드를 엮어 LLM에게 해결책을 묻습니다.
**1. 검색 (Retrieval)**
이상 탐지 모델이 뱉어낸 **에러 로그 메시지**를 쿼리(Query)로 사용하여 Vector DB를 검색합니다.
• **방식:** 코사인 유사도(Cosine Similarity) 계산.
• **결과:** 에러 로그와 가장 의미적으로 유사한 소스 코드 Top-3 청크를 가져옵니다.
**2. 프롬프트 엔지니어링 (Input Construction)**
LLM에게 질문할 내용을 정형화된 양식으로 만듭니다.Prompt 예시:
"당신은 시니어 개발자입니다. 아래 상황을 분석하세요.
[에러 로그]: Connection Timeout at PaymentGateway
[관련 소스 코드]: (Vector DB에서 가져온 코드 ...)
**요청 사항:**
1. 에러의 원인은 무엇인가?
2. 코드를 어떻게 수정해야 하는가? (수정된 코드 블록 제시)"
**3. 생성 (Generation)**
**CodeLlama-70B** 모델이 입력된 문맥을 바탕으로 답변을 생성합니다.
• **In-Context Learning:** 모델 가중치를 업데이트하는 학습이 아니라, 주어진 프롬프트(Context) 안에서 답을 찾는 추론 과정입니다.
**💡 논문 작성을 위한 Tip (학습 방식 서술 전략)**
논문에 이 내용을 쓰실 때, 아래 포인트를 강조하시면 좋습니다.
1. **LogBERT 부분:** "Labeling 된 데이터(정답지)를 구하기 힘든 현실적인 상황을 고려하여, **비지도 학습(Unsupervised) 방식**인 MLM을 채택했다."
2. **RAG 부분:** "소스 코드는 빈번하게 변경되므로, 매번 모델을 재학습(Fine-tuning)하는 것은 비효율적이다. 따라서 **검색 기반(Retrieval-based) 접근**을 통해 항상 최신 코드를 반영하도록 설계했다."
3. **DGX 환경:** "대규모 연산이 필요한 LogBERT 학습과 70B 규모의 LLM 추론을 위해 **NVIDIA DGX Station의 Multi-GPU 병렬 처리**를 활용하여 실시간성을 확보했다."
이 구조대로 논문을 전개하시면, **이론적 배경(Why)**과 **구현 상세(How)**가 완벽하게 조화된 훌륭한 논문이 될 것입니다.

[상세 방향](thesis-project/data-preprocessing.md)

[데이터 전처리](../bbp/engineering-wiki/data-analysis-basics/data.csv)

[radar-preprocessing](thesis-project/radar-preprocessing.md)

[GPU 셋팅](thesis-project/GPU-setting.md)