# 데이터 전처리

로그 데이터 가공(Log Preprocessing)은 비정형 텍스트인 로그를 AI 모델이 이해할 수 있는 **'의미 있는 숫자'**나 **'구조화된 데이터'**로 변환하는 핵심 과정입니다. 특히 사용하시는 LogBERT와 RAG 시스템을 위해서는 다음과 같은 4단계 가공 방법이 필요합니다.

---

### 1. 로그 파싱 (Log Parsing): 비정형에서 정형으로

가장 먼저 수행해야 할 작업은 로그 메시지에서 매번 바뀌는 **변수(Parameter)**를 제거하고 공통된 **템플릿(Template)**을 추출하는 것입니다.

- **방법:** **Drain3** 알고리즘을 주로 사용합니다.
- **가공 예시:**
    - **Raw:** `2025-12-08 17:54:36 ERROR [manager] Connection timeout from 192.168.0.1`
    - **Template:** `ERROR [manager] Connection timeout from <*>`  (이것을 **Event ID 1**로 정의)
    - **Parameters:** `[192.168.0.1]`
- **효과:** 수백만 개의 로그 줄을 수십~수백 개의 '이벤트 유형(Event ID)'으로 압축하여 모델의 학습 효율을 극대화합니다.

---

### 2. 세션화 (Sessionization): 단어에서 문장으로

로그 한 줄만으로는 장애를 판단하기 어렵습니다. 연관된 로그들을 하나의 흐름(Sequence)으로 묶어야 합니다.

- **방법 A (Trace ID 기준):** MSA 환경에서 가장 권장되는 방법입니다. Gateway를 통해 들어온 요청이 여러 서비스를 거칠 때 공유하는 ID를 기준으로 묶습니다.
- **방법 B (Sliding Window):** Trace ID가 없는 경우(예: Eureka 내부 로그), 특정 시간(예: 5분) 또는 특정 로그 개수(예: 20줄) 단위로 창(Window)을 만들어 묶습니다.
- **가공 결과:** `[Event_1, Event_5, Event_1, Event_12, Event_3]` 과 같은 **이벤트 시퀀스**가 생성됩니다. 이것이 LogBERT의 입력값이 됩니다.

---

### 3. 데이터 인코딩 및 토큰화 (Encoding & Tokenization)

추출된 Event ID 시퀀스를 모델이 연산할 수 있는 수치로 변환합니다.

- **Integer Encoding:** 각 Event ID에 고유 숫자를 부여합니다 (예: Event_1 → 1).
- **Special Tokens 추가:** BERT 모델의 특성에 맞춰 시퀀스의 시작`[CLS]`, 끝`[SEP]`, 그리고 학습을 위한 마스크`[MASK]` 토큰을 삽입합니다.
- **Padding:** 모든 시퀀스의 길이를 동일하게 맞추기 위해 짧은 시퀀스 뒤에 `0`을 채워 넣습니다.

---

### 4. RAG를 위한 메타데이터 결합 (Metadata Enrichment)

Phase 3(조치 가이드 생성)을 위해서는 숫자 데이터뿐만 아니라 분석에 필요한 원본 정보도 잘 보관해야 합니다.

- **로그 레벨 태깅:** ERROR, WARN 로그가 포함된 시퀀스는 별도로 표시하여 우선순위를 부여합니다.
- **서비스명 결합:** `manager.log`, `research.log` 등 어떤 마이크로서비스에서 발생했는지 정보를 로그 앞에 붙여 LLM이 소스 코드를 찾을 범위를 좁혀줍니다.
- **Hibernate 쿼리 가공:** 사용자님의 로그에 많은 SQL 쿼리는 매우 길기 때문에, SQL의 핵심(SELECT, UPDATE 등)과 테이블명만 남기고 가공하여 LLM의 토큰 소모를 줄입니다.

---

### 📋 요약: 로그 가공 파이프라인 흐름도

1. **Ingestion:** 폐쇄망 내 여러 서버의 로그(`.log`)를 DGX로 수집.
2. **Cleaning:** 의미 없는 공백, 특수문자, 시스템 배너(Spring 로고 등) 제거.
3. **Parsing (Drain3):** 로그를 `Event ID`와 `Parameter`로 분리.
4. **Grouping:** 시간 또는 ID 기반으로 로그 묶음(Sequence) 생성.
5. **Vectorization:** LogBERT 학습용 숫자 시퀀스와 RAG 검색용 텍스트 조각을 동시에 생성.

이 과정이 완료되면 **"정상 시퀀스 데이터셋"**은 모델 학습에 쓰이고, **"장애 시퀀스 + 원본 텍스트"**는 실시간 탐지 및 RAG 검색 쿼리로 활용됩니다. 이 중 어느 단계의 구체적인 구현 코드(예: Python Drain3 설정)가 궁금하신가요?