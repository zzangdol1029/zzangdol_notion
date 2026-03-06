# 상세 방향

제공해주신 로그 파일들(`eureka`, `research`, `gateway`, `manager`, `fs`)은 전형적인 **MSA(Microservices Architecture)** 환경의 데이터입니다. 특히 `kr.re.bbp`라는 공통 패키지와 Spring Boot 2.7.12, Hibernate, Eureka 등을 사용하는 복합적인 시스템입니다.
이 환경을 바탕으로, 앞서 구상하신 3단계(Phase) 시스템을 **폐쇄망 환경**에서 실제로 구축하기 위한 상세 가이드를 정리해 드립니다.
**Phase 1. 로그 이상 탐지 (LogBERT Detector) 구축**
이 단계의 목적은 수많은 `INFO` 로그 사이에서 평소와 다른 패턴(예: 갑작스러운 하트비트 중단, 특정 DB 쿼리 지연)을 자동으로 찾아내는 것입니다.
1. **로그 파싱 규칙 정의 (Drain3 활용)**
    ◦ **작업 내용:** `research.log`나 `manager.log`를 보면 `2025-12-08 17:54:36.060 DEBUG ...`와 같은 비정형 텍스트입니다. 이를 `[Timestamp] [Level] [Thread] [Logger] [Message]` 형태로 정형화합니다.
    ◦ **상세 방법:** Drain3를 사용하여 메시지 본문에서 가변적인 값(IP, ID, 시간)을 `<*>`로 치환하고 **Log Event ID**를 생성합니다.
        ▪ 예: `Running the evict task with compensationTime <*>ms` $\rightarrow$ `Event_101`
2. **데이터 세션화 (Sessionization)**
    ◦ **작업 내용:** 개별 로그 한 줄이 아닌, 연관된 로그 묶음(Sequence)을 만듭니다.
    ◦ **상세 방법:** * **Trace ID 기준:** `gateway.log` 등에서 확인되는 Trace ID를 사용하여 하나의 요청이 흐르는 경로를 묶습니다.
        ▪ **윈도우 기준:** Trace ID가 없는 `eureka.log` 등은 '1분 단위' 또는 '특정 Thread' 기준으로 로그를 시퀀스화합니다.
3. **오프라인 LogBERT 학습**
    ◦ **작업 내용:** 정상 상태의 로그 시퀀스를 학습시켜 "정상 문맥"을 이해시킵니다.
    ◦ **상세 방법:** * 폐쇄망 내부의 DGX 스테이션에서 PyTorch 환경을 구성합니다.
        ▪ 로그 시퀀스의 15%를 마스킹([MASK])하고 주변 로그를 통해 이를 맞추는 **Masked Language Modeling(MLM)** 학습을 수행합니다.
**Phase 2. 소스 코드 지식 베이스 (Mapper) 구축**
로그에서 이상이 발견되었을 때, 어떤 소스 코드와 연관 있는지 찾아내기 위한 검색 엔진을 만드는 단계입니다.
1. **소스 코드 반입 및 전처리**
    ◦ **작업 내용:** 폐쇄망으로 `kr.re.bbp` 하위의 전체 소스 코드와 Spring Cloud Eureka 등 프레임워크 소스를 반입합니다.
    ◦ **상세 방법:** * `RecursiveCharacterTextSplitter`가 아닌 `Language.JAVA`를 지원하는 **CodeSplitter**를 사용합니다.
        ▪ **Chunk 단위:** 클래스 단위가 아닌 **메소드(Method) 단위**로 자릅니다. 각 메소드 위에 클래스명과 패키지 경로를 주석으로 붙여 문맥을 보존합니다.
2. **임베딩 및 벡터 저장 (Vector Indexing)**
    ◦ **작업 내용:** `bge-m3` 모델을 사용하여 코드 조각을 벡터로 변환합니다.
    ◦ **상세 방법:** * **모델 로드:** 인터넷이 안 되므로 로컬 경로에서 `AutoModel.from_pretrained('./weights/bge-m3')`로 로드합니다.
        ▪ **저장:** ChromaDB 또는 FAISS를 사용하여 벡터화된 코드를 저장합니다. 이때 로그 레벨(ERROR, WARN)과 연관된 키워드를 메타데이터로 함께 저장하여 검색 효율을 높입니다.
**Phase 3. 조치 가이드 생성 (Doctor - RAG Inference)**
이상 징후가 포착되면 LLM이 관련 코드와 로그를 분석하여 해결책을 제시하는 최종 단계입니다.
1. **이상 탐지 트리거 및 검색 (Retrieval)**
    ◦ **작업 내용:** Phase 1에서 Anomaly Score가 임계치를 넘으면, 해당 로그 메시지를 쿼리로 사용하여 Phase 2의 DB에서 코드를 찾습니다.
    ◦ **상세 방법:** * 예: `AbstractInstanceRegistry`에서 에러 발생 시, 해당 클래스의 소스 코드와 Eureka 설정(yml) 가이드 청크를 Top-3 추출합니다.
2. **오프라인 LLM 추론 (In-Context Learning)**
    ◦ **작업 내용:** DGX 스테이션에 올린 CodeLlama-70B 모델에 로그와 코드를 한꺼번에 입력합니다.
    ◦ **상세 방법:** * **프롬프트 구성:** "너는 시니어 개발자이자 운영 전문가야. 아래 [로그]와 [소스코드]를 분석해서 (1) 발생 원인 (2) 예상되는 문제 (3) 수정해야 할 소스 코드나 설정값 을 한국어로 자세히 설명해줘."
        ▪ **Serving:** Ollama나 vLLM을 사용하여 추론 속도를 최적화합니다.
3. **최종 결과 시각화 및 피드백**
    ◦ **작업 내용:** 관리자 대시보드에 에러 로그와 함께 LLM이 생성한 조치 가이드를 출력합니다.
    ◦ **상세 방법:** 운영자가 가이드가 적절했는지 체크(Thumbs up/down)하면, 이 데이터를 나중에 모델 미세 조정(Fine-tuning)에 활용합니다.
**💡 폐쇄망 환경을 위한 기술적 팁**
1. **의존성 패키지 관리:** 모든 Python 라이브러리는 외부에서 `pip download -d ./packages -r requirements.txt`로 다운로드하여 반입한 뒤, 내부에서 `pip install --no-index --find-links=./packages`로 설치해야 합니다.
2. **DGX 자원 할당:** * **Phase 1(학습):** GPU 1~2장을 사용하여 주기적으로(예: 일주일 단위) 최신 로그를 재학습합니다.
    ◦ **Phase 3(추론):** 70B 모델은 VRAM 소모가 크므로, 4-bit 또는 8-bit 양자화(Quantization)를 적용하여 GPU 2~4장을 묶어(Multi-GPU) 서빙하는 것이 좋습니다.
3. **로그 보안:** 로그 내에 개인정보나 보안 민감 정보가 있다면, Phase 1의 전처리 과정에서 반드시 마스킹(Anonymization) 처리를 해야 합니다.
이 흐름대로 진행하시면 논문에서 **"실제 MSA 환경의 복합 로그를 분석하고 코드 수준의 해결책을 제시하는 보안 최적화 시스템"**이라는 강력한 주제를 완성하실 수 있습니다. 구체적인 코드 구현(예: LangChain의 Java 코드 분할 설정 등)이 필요하시면 더 말씀해주세요.