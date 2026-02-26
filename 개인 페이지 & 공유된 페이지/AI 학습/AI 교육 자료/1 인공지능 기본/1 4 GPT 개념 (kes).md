# 1.4 GPT 개념 (kes)

# ✅ 1. GPT의 기반: 자연어처리(NLP)

GPT는 기본적으로 **자연어처리(NLP)** 문제를 해결하기 위한 모델입니다.

### 🔹 NLP의 핵심 과제

| 유형 | 설명 | 예시 |
| --- | --- | --- |
| 텍스트 생성 | 다음 단어 예측 | GPT, ChatGPT |
| 문장 분류 | 감정 분석, 스팸 분류 | 긍/부정 |
| 질의응답 | 질문에 대한 문맥 기반 답변 | ChatGPT, Siri |
| 기계 번역 | 언어 간 변환 | 영어 → 한국어 |
| 요약 | 긴 문서 요약 | 기사 요약 |

---

# ✅ 2. GPT의 핵심 구조: 딥러닝 + Transformer

## 🔸 2.1 딥러닝 기반

- **대규모 신경망 아키텍처 사용** (수십~수천 개 레이어)
- 파라미터 수: GPT-2 (1.5억), GPT-3 (1750억), GPT-4 (추정 1조+)

## 🔸 2.2 Transformer 구조 (GPT의 뼈대)

GPT는 **Transformer Decoder 구조**만 사용합니다.
(※ Transformer는 Encoder와 Decoder로 구성되는데, GPT는 Decoder만 씁니다.)

### 🔹 Transformer 구성 요소

| 구성 | 설명 |
| --- | --- |
| Token Embedding | 단어를 고차원 벡터로 변환 |
| Positional Encoding | 순서 정보를 더함 (위치 인식) |
| Multi-head Self-Attention | 토큰 간 관계를 동시 계산 |
| Feed Forward Network | 정보 변환 및 비선형 처리 |
| Layer Normalization | 안정적 학습 |
| Residual Connection | 기울기 손실 방지 |

<aside>
💡

Transformer 구성 요소 (GPT 내부 뇌 구조)

| 구성 요소 | 설명 |
| --- | --- |
| **Token Embedding** | 단어를 숫자로 바꾸고, 벡터로 변환해 의미를 담음 |
| **Positional Encoding** | 단어의 **순서 정보**를 더함 (누가 먼저 나왔는지 알아야 하니까!) |
| **Multi-head Self-Attention** | **모든 단어끼리의 관계**를 동시에 계산함 (예: "he"가 누구를 지칭하는지 판단 등) |
| **Feed Forward Network** | 앞에서 받은 정보를 처리하고, 다음 단계로 보냄 |
| **Layer Normalization** | 학습이 너무 요동치지 않게 안정화 |
| **Residual Connection** | 중요한 정보를 잃지 않게 기존 정보를 더함 (→ 기울기 소실 방지) |
</aside>

### 🔹 GPT의 입력/출력 구조

```
mathematica
복사편집
Input:  "The weather is"
         ↓
Tokenize → [101, 302, 119, ...] => 단어를 숫자로 변환
         ↓
Transformer Layers (x N) => 수십 개의 층을 통과하면서 정보 처리
         ↓
Output logits: [p1, p2, ..., pn] => 다음 단어 후보들의 확률 분포
         ↓
다음 단어 확률 분포로부터 샘플링 ("nice", "bad", 등)=> 가장 그럴듯한 단어를 선택 → "nice"

```

---

# ✅ 3. GPT 학습 방식

## 🔸 3.1 언어 모델링 (Language Modeling)

### 목표:

> "이전 단어들을 보고 다음 단어를 예측하라"
> 

수식:

P(w1,w2,...,wn)=ΠP(wt∣w1,...,wt−1)P(w₁, w₂, ..., wₙ) = Π P(wₜ | w₁, ..., wₜ₋₁)

P(w1,w2,...,wn)=ΠP(wt∣w1,...,wt−1)

### 학습 방식:

- 수많은 문장 데이터를 토큰화하여 입력
- 손실 함수: **Cross-Entropy Loss**
    - 실제 다음 단어와 예측 확률 분포 간 차이를 최소화

## 🔸 3.2 Pretraining (사전 학습)

- **웹/위키/책 등 대규모 텍스트 코퍼스**로 무작정 학습
- 학습 목표: 단어 관계/패턴/문법을 암묵적으로 학습
- Self-supervised 방식 (라벨 없이 학습)

## 🔸 3.3 Fine-tuning (후속 학습)

- 특정 목적에 맞는 소규모 데이터로 추가 학습
- 예: 법률, 의료 등 도메인 지식 반영

## 🔸 3.4 RLHF (Reinforcement Learning with Human Feedback)

- 사용자 선호도를 반영한 강화학습 적용
- 보상 모델로 응답의 품질을 평가하고, 최적화

---

# ✅ 4. LangChain: GPT 응용 기술의 프레임워크

LangChain은 LLM(GPT 포함)을 실제 애플리케이션에 **체계적이고 유연하게 연결**할 수 있도록 만든 파이프라인 프레임워크입니다.

## 🔸 4.1 핵심 개념

| 개념 | 설명 |
| --- | --- |
| **LLMWrapper** | OpenAI API 등을 통해 GPT 호출 |
| **PromptTemplate** | 입력 프롬프트를 유동적으로 구성 |
| **Chain** | 여러 연산 흐름을 체인으로 연결 |
| **Memory** | 이전 대화 저장 및 참조 |
| **Tool / Agent** | 검색, 계산, DB질의 등 외부 연산 결합 |
| **Retriever** | 문서 검색기능 (Vector DB) |

## 🔸 4.2 사용 흐름 예시

```
text
복사편집
사용자 질문
   ↓
PromptTemplate + 과거 대화 + 문서 검색 결과
   ↓
LLM에 전달 (GPT 호출)
   ↓
응답 생성
   ↓
Memory 업데이트 및 응답 전달

```

---

# ✅ 5. 전체 흐름 요약

```
text
복사편집
[NLP 문제] → [딥러닝 모델 필요] → [Transformer 구조 선택] →
[GPT 방식으로 사전학습] → [Fine-tuning or RLHF] →
[LangChain으로 실용화 연결 (웹앱, RAG, 에이전트 등)]

```

---

# ✅ 시각 요약

```
text
복사편집
┌─────────────┐
│ 자연어 처리 │ ← 사용자 질문
└────┬────────┘
     ↓
┌──────────────────────────┐
│ GPT (Transformer 기반)   │
│ - Pretraining            │
│ - Fine-tuning            │
└────┬────────┬────────────┘
     ↓        ↓
 [API 호출] [LangChain → Chain, Tool, Memory]
               ↓
          실제 응용 서비스
          (챗봇, 검색, 문서 요약 등)

```

---

## 📌 참고: GPT 기반 활용 예시

| 응용 | 설명 |
| --- | --- |
| ChatGPT | 대화형 인터페이스 |
| RAG | GPT + 벡터 검색 기반 문서 QA |
| AutoGPT / Agent | GPT가 자체 목표를 설정하고 연속적 행동 |
| LangChain | 응답 흐름 + 툴 + 기억 기능 조합 |

[GPT 상세](1%204%20GPT%20%EA%B0%9C%EB%85%90%20(kes)/GPT%20%EC%83%81%EC%84%B8.md)