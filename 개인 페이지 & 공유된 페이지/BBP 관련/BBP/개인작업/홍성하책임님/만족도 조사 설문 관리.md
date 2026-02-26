# 만족도 조사 설문 관리

### 1. **Survey (설문)**

> 설문 기본 정보 저장
> 

| 필드명 | 타입 | 설명 |
| --- | --- | --- |
| survey_id | PK, UUID | 설문 고유 ID |
| title | VARCHAR | 설문 제목 |
| description | TEXT | 설문 설명 |
| target_group | VARCHAR | 대상자 정보 (예: 부서, 그룹) |
| start_date | DATE/TIMESTAMP | 설문 시작일 |
| end_date | DATE/TIMESTAMP | 설문 종료일 |
| status | ENUM | active, inactive, deleted 등 |
| use_yn | bpchar | 사용여부 |
| del_yn | bpchar | 삭제여부 |
| rgtr_id | VARCHAR | 등록자 |
| reg_dt | TIMESTAMP | 생성 일시 |
| mdfr_id | VARCHAR | 수정자 |
| updated_at | TIMESTAMP | 수정 일시 |

---

### 2. **Survey_Question (설문 문항)**

> 설문에 포함된 문항 정보
> 

| 필드명 | 타입 | 설명 |
| --- | --- | --- |
| question_id | PK, UUID | 문항 고유 ID |
| survey_id | FK, UUID | 소속 설문 ID |
| question_text | TEXT | 질문 내용 |
| question_type | ENUM | 단일선택, 복수선택, 주관식 |
| question_order | INT | 문항 순서 |
| is_required | BOOLEAN | 필수 여부 |

---

### 3. **Survey_Option (선택지)**

> 객관식 문항의 보기 항목 저장
> 

| 필드명 | 타입 | 설명 |
| --- | --- | --- |
| option_id | PK, UUID | 선택지 ID |
| question_id | FK, UUID | 소속 문항 ID |
| option_text | VARCHAR | 보기 내용 |
| option_order | INT | 보기 순서 |

---

### 4. **Survey_Response (설문 응답 메타)**

> 사용자 응답 세션(응답자 단위)
> 

| 필드명 | 타입 | 설명 |
| --- | --- | --- |
| response_id | PK, UUID | 응답 고유 ID |
| survey_id | FK, UUID | 설문 ID |
| respondent_id | VARCHAR | 응답자 ID (또는 익명 처리) |
| submitted_at | TIMESTAMP | 제출 시간 |

---

### 5. **Survey_Answer (문항별 응답)**

> 실제 응답 내용 저장 (문항별)
> 

| 필드명 | 타입 | 설명 |
| --- | --- | --- |
| answer_id | PK, UUID | 응답 ID |
| response_id | FK, UUID | 소속 응답 세션 ID |
| question_id | FK, UUID | 응답한 문항 ID |
| answer_text | TEXT | 주관식 답변 또는 선택지 ID들 (JSON 등으로 처리) |

---

### 🔁 관계 요약 (ERD 구조)

```
scss
복사편집
Survey (1) --- (N) Survey_Question (1) --- (N) Survey_Option
Survey (1) --- (N) Survey_Response (1) --- (N) Survey_Answer

```

---

### 💡 참고 사항

- **question_type**에 따라 `Survey_Option`을 사용하거나 사용하지 않음 (주관식 제외)
- `answer_text`는 선택형일 경우 선택지 ID 저장 (단일/복수 선택), 주관식일 경우 직접 입력값 저장
- `status` 필드로 삭제 여부/활성 여부 관리 (논리 삭제)

---

---

## ✅ 전체 구조 요약

전체 흐름 요약

1. 관리자는 **Survey**(설문) 등록 → 여러 **Survey_Question**(문항) 추가 → 선택형 문항에는 **Survey_Option**(선택지) 추가
2. 사용자가 설문에 응답 → **Survey_Response**(응답 메타 생성) → 각 문항에 대한 응답은 **Survey_Answer**에 저장
3. 관리자 페이지에서는 이 데이터들을 조회/수정/삭제/통계로 활용

---

## 📘 테이블별 상세 설명

---

### ### 1. **Survey** — 설문 기본 정보 테이블

| 항목 | 설명 |  |
| --- | --- | --- |
| 사용 위치 | 설문 목록 조회, 설문 등록/수정/삭제, 설문 응답 시작 시 |  |
| 생성 시점 | 관리자가 설문을 등록할 때 생성 |  |
| 매핑 관계 | `Survey_Question`과 1:N / `Survey_Response`와 1:N |  |
| 주요 활용 형태 | 설문 조회 리스트, 설문 응답 링크, 설문 통계 기준 |  |
| 예시 데이터 형태 |  |  |

```json
json
복사편집
{
  "survey_id": "s001",
  "title": "2025년 상반기 교육 만족도 조사",
  "description": "교육 수료 후 만족도를 조사합니다.",
  "start_date": "2025-08-01",
  "end_date": "2025-08-20",
  "status": "active"
}

```

---

### ### 2. **Survey_Question** — 설문 문항 테이블

| 항목 | 설명 |
| --- | --- |
| 사용 위치 | 설문 등록 시 문항 구성, 설문 응답 화면 렌더링 시 |
| 생성 시점 | 설문 등록 또는 수정 시 관리자가 문항 추가할 때 |
| 매핑 관계 | `Survey`와 N:1 / `Survey_Option`과 1:N / `Survey_Answer`와 1:N |
| 주요 활용 형태 | 설문 페이지에서 질문 출력 및 문항별 유형에 따라 UI 구성 |
| 예시 데이터 형태 |  |

```json
json
복사편집
{
  "question_id": "q001",
  "survey_id": "s001",
  "question_text": "강의 내용이 유익했나요?",
  "question_type": "single_choice",
  "question_order": 1,
  "is_required": true}

```

---

### ### 3. **Survey_Option** — 객관식 문항의 보기/선택지 테이블

| 항목 | 설명 |
| --- | --- |
| 사용 위치 | 단일/복수 선택형 문항의 보기 출력 시 |
| 생성 시점 | 객관식 문항 추가 시 관리자가 선택지를 입력할 때 |
| 매핑 관계 | `Survey_Question`과 N:1 |
| 주요 활용 형태 | 보기 렌더링, 선택 값 저장 시 참조 |
| 예시 데이터 형태 |  |

```json
json
복사편집
{
  "option_id": "o001",
  "question_id": "q001",
  "option_text": "매우 그렇다",
  "option_order": 1
}

```

---

### ### 4. **Survey_Response** — 사용자 설문 응답 세션 메타

| 항목 | 설명 |
| --- | --- |
| 사용 위치 | 사용자가 설문을 제출할 때 생성됨 |
| 생성 시점 | 설문 응답 완료 시 1회 생성 |
| 매핑 관계 | `Survey`와 N:1 / `Survey_Answer`와 1:N |
| 주요 활용 형태 | 설문 응답 집계, 응답자 단위 통계 |
| 예시 데이터 형태 |  |

```json
json
복사편집
{
  "response_id": "r001",
  "survey_id": "s001",
  "respondent_id": "user001",
  "submitted_at": "2025-08-12T13:00:00"
}

```

---

### ### 5. **Survey_Answer** — 각 문항에 대한 실제 응답 값

| 항목 | 설명 |
| --- | --- |
| 사용 위치 | 사용자가 설문 응답 시 문항별로 저장됨 |
| 생성 시점 | 설문 응답 제출 시 `Survey_Response`와 함께 생성 |
| 매핑 관계 | `Survey_Response`과 N:1 / `Survey_Question`과 N:1 |
| 주요 활용 형태 | 개별 문항 응답 통계 분석, 주관식 분석 |
| 예시 데이터 형태 (선택형) |  |

```json
json
복사편집
{
  "answer_id": "a001",
  "response_id": "r001",
  "question_id": "q001",
  "answer_text": "o001"   // 선택한 option_id
}

```

| 예시 데이터 형태 (복수 선택형) |

```json
json
복사편집
{
  "answer_text": "[\"o001\", \"o002\"]"   // JSON 배열 형식
}

```

| 예시 데이터 형태 (주관식) |

```json
json
복사편집
{
  "answer_text": "강의 내용이 체계적이어서 좋았습니다."
}

```

---

## 🔗 매핑 관계 도식 (관계형 구조)

```
scss
복사편집
Survey (1)
  └── Survey_Question (N)
        └── Survey_Option (N) ← [선택형 문항인 경우만]
  └── Survey_Response (N)
        └── Survey_Answer (N)
              └── Survey_Question (참조)

```

---

## 📊 데이터 흐름 예시: 등록 → 응답 → 조회

### 1. 설문 등록

- `Survey` 1건 생성
- `Survey_Question` 여러 건 생성
- 각 객관식 문항에 대해 `Survey_Option` 여러 건 생성

### 2. 설문 응답

- 사용자가 설문 응답 → `Survey_Response` 생성 (1건)
- 각 문항에 대해 `Survey_Answer` 생성 (질문 수만큼)

### 3. 응답 조회

- 관리자는 특정 `Survey` 조회 → `Survey_Response` 집계
- 문항별로 `Survey_Answer`를 `question_id`로 그룹핑하여 응답 분석

---

## 💡 활용 예시: 관리화면에서 조회 시

| 조회 화면 | 필요한 테이블 |
| --- | --- |
| 설문 목록 | Survey |
| 설문 상세(문항 포함) | Survey, Survey_Question, Survey_Option |
| 응답 통계 | Survey_Response, Survey_Answer, Survey_Question, Survey_Option |
| 특정 응답자 상세 | Survey_Response, Survey_Answer, Survey_Question, Survey_Option |

---

## ✅ 결론

| 역할 | 테이블 | 설명 |
| --- | --- | --- |
| 설문 구조 정의 | `Survey`, `Survey_Question`, `Survey_Option` | 설문 등록 시 구성 |
| 설문 응답 처리 | `Survey_Response`, `Survey_Answer` | 사용자 응답 저장 |
| 조회 및 통계 | 전 테이블 | 설문/문항/응답자별 통계 집계, 응답 결과 조회 등 |

---

## ✅ 설문 통계 개요

설문 응답 결과를 분석해 관리자에게 **유의미한 피드백**을 제공하는 것이 목적

---

## 📊 제공 가능한 통계 항목 (기본 기능 기준)

| 통계 항목 | 설명 |
| --- | --- |
| 전체 응답자 수 | 설문에 응답한 총 인원 수 |
| 문항별 응답 통계 | 각 문항에 대한 응답 비율, 선택지별 응답 수 |
| 응답률 | (응답자 수 / 발송자 수) * 100 |
| 주관식 응답 모음 | 주관식 답변들을 나열 또는 키워드 분석 |
| 기간별 응답 추이 | 날짜별 응답자 수 추이 |
| 응답 미완료 사용자(선택) | 발송했으나 응답하지 않은 사람 (대상자 관리 시스템과 연동된 경우) |

---

## 🧩 데이터 모델을 기반으로 한 통계 산출 방법

### 1. ✅ 전체 응답자 수

**테이블**: `Survey_Response`

**SQL 예시**:

```sql
sql
복사편집
SELECT COUNT(*) AS total_responses
FROM Survey_Response
WHERE survey_id = 's001';

```

---

### 2. ✅ 문항별 응답 통계 (객관식)

**테이블**: `Survey_Answer`, `Survey_Question`, `Survey_Option`

**설명**: 선택지별 응답 수를 구함

### (A) 단일 선택형

**SQL 예시**:

```sql
sql
복사편집
SELECT
  q.question_text,
  o.option_text,
  COUNT(a.answer_text) AS response_count
FROM Survey_Answer a
JOIN Survey_Question q ON a.question_id = q.question_id
JOIN Survey_Option o ON a.answer_text = o.option_id
WHERE q.survey_id = 's001'
  AND q.question_type = 'single_choice'
GROUP BY q.question_text, o.option_text
ORDER BY q.question_text;

```

### (B) 복수 선택형

복수 선택형은 `answer_text`에 `"["o001","o002"]"` 와 같이 저장되어 있어 **파싱 필요**

→ JSON 파싱 또는 `UNNEST` 로직 필요 (DBMS에 따라 다름)

**PostgreSQL 예시**:

```sql
sql
복사편집
SELECT
  q.question_text,
  o.option_text,
  COUNT(*) AS response_count
FROM Survey_Answer a
JOIN Survey_Question q ON a.question_id = q.question_id,
LATERAL jsonb_array_elements_text(a.answer_text::jsonb) AS option_id
JOIN Survey_Option o ON o.option_id = option_id
WHERE q.survey_id = 's001'
  AND q.question_type = 'multiple_choice'
GROUP BY q.question_text, o.option_text;

```

---

### 3. ✅ 주관식 문항 응답 모음

**테이블**: `Survey_Answer`, `Survey_Question`

**SQL 예시**:

```sql
sql
복사편집
SELECT q.question_text, a.answer_text
FROM Survey_Answer a
JOIN Survey_Question q ON a.question_id = q.question_id
WHERE q.survey_id = 's001'
  AND q.question_type = 'subjective';

```

💡 *이 결과는 텍스트 분석으로 확장 가능 (예: 키워드 추출, 감성 분석)*

---

### 4. ✅ 응답률

> 응답률 = 응답자 수 / 전체 대상자 수
> 
> 
> ※ 대상자 수는 별도의 대상자 테이블(예: `Survey_Target`)이 있어야 계산 가능
> 

**예상 테이블 추가**:

```sql
sql
복사편집
-- Survey_Target 테이블 예시
CREATE TABLE Survey_Target (
  survey_id UUID,
  respondent_id VARCHAR
);

```

**SQL 예시**:

```sql
sql
복사편집
SELECT
  (SELECT COUNT(DISTINCT respondent_id)
   FROM Survey_Response
   WHERE survey_id = 's001')
  /
  (SELECT COUNT(*)
   FROM Survey_Target
   WHERE survey_id = 's001')
  * 100 AS response_rate;

```

---

### 5. ✅ 날짜별 응답 추이

**테이블**: `Survey_Response`

**SQL 예시**:

```sql
sql
복사편집
SELECT DATE(submitted_at) AS response_date, COUNT(*) AS daily_count
FROM Survey_Response
WHERE survey_id = 's001'
GROUP BY DATE(submitted_at)
ORDER BY response_date;

```

이 결과는 **차트로 시각화**하면 매우 유용합니다.

→ 선형 그래프, 바 차트 등으로 보여주기 적합

---

## 📌 통계를 위해 고려해야 할 추가 설계 포인트

| 항목 | 설명 |
| --- | --- |
| JSON 파싱 지원 여부 | 복수 선택형 답변은 JSON 또는 CSV로 저장되므로 파싱 처리 필요 |
| 응답 대상자 테이블 | 응답률 계산 등 통계 목적상 필요 |
| 로그성 데이터 | 응답 시작 시간, 소요 시간 등 추가 수집 시 유용 |
| 통계용 뷰(View) 생성 | 복잡한 통계를 위한 DB View 정의 권장 |
| 데이터 익명화 | 민감한 데이터 포함 시 분석용 뷰/결과는 익명 처리 필요 |

---

## 🎯 관리자 페이지 통계 UI 예시 흐름

| 기능 화면 | 통계 데이터 |
| --- | --- |
| 설문 응답 요약 | 전체 응답자 수, 응답률, 응답 추이 그래프 |
| 문항별 통계 | 선택지별 응답 비율 파이차트/바차트 |
| 주관식 응답 | 전체 리스트, 키워드 워드클라우드 |
| 응답자 목록 | 사용자 ID, 응답 시간 등 |

---

## 🧠 결론

통계 기능은 단순 카운트부터 고급 분석까지 확장 가능하며,

기존 설계된 테이블만으로도 다음을 충분히 지원

- 실시간 응답 집계
- 문항별 상세 분석
- 주관식 응답 수집
- 응답률 분석
- 시계열 추이 확인

---

이 통계 설계를 기반으로

- 📈 시각화 UI 설계
- 📊 통계 API 명세
- 📂 통계 PDF/Excel 보고서 출력

같은 고급 기능으로 확장 가능.