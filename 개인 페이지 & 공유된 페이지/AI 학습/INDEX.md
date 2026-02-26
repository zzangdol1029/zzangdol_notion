# AI 학습

AI·머신러닝·딥러닝 관련 교육 자료, 심화과정, 세미나 문서를 통합 정리한 공간입니다.

---

## 구성 개요

| 영역 | 설명 |
|------|------|
| [**AI 기초 교육**](#1-ai-기초-교육) | AI 정의, 머신러닝, 딥러닝, GPT/LLM 개념 체계적 정리 |
| [**AI 심화과정**](#2-ai-심화과정) | 8주간 심화 교육 (실습, 프로젝트, 발표) |
| [**세미나·단기 교육**](#3-세미나--단기-교육) | AI 6시간 속성, MLflow RAG 평가 웨비나 등 |

---

## 1. AI 기초 교육

체계적으로 구성된 AI 교육 자료입니다. 순서대로 학습하면 됩니다.

### 1단계: 인공지능 개요

| 순서 | 문서 | 핵심 내용 |
|------|------|----------|
| 1.1 | [AI의 정의, 주요분류, 활용 범위](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/1%20%EC%9D%B8%EA%B3%B5%EC%A7%80%EB%8A%A5%20%EA%B8%B0%EB%B3%B8/1%201%20AI%EC%9D%98%20%EC%A0%95%EC%9D%98%2C%20%EC%A3%BC%EC%9A%94%EB%B6%84%EB%A5%98%2C%20%ED%99%9C%EC%9A%A9%20%EB%B2%94%EC%9C%84%28kes%29%2023ae5fc43e2080cba00bfd739b3ad9e8.md) | 규칙기반 AI, ML, DL 분류 / NLP, LLM, 생성형 AI |
| 1.2 | [머신러닝 개념](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/1%20%EC%9D%B8%EA%B3%B5%EC%A7%80%EB%8A%A5%20%EA%B8%B0%EB%B3%B8/1%202%20%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D%20%EA%B0%9C%EB%85%90%28kes%29%2023ae5fc43e20803fa956c40934b3c55c.md) | 지도/비지도/준지도/강화학습, 학습 과정 |
| 1.3 | [딥러닝 개념](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/1%20%EC%9D%B8%EA%B3%B5%EC%A7%80%EB%8A%A5%20%EA%B8%B0%EB%B3%B8/1%203%20%EB%94%A5%EB%9F%AC%EB%8B%9D%20%EA%B0%9C%EB%85%90%20%28kes%29%2023be5fc43e208090ac97f7c19d053556.md) | 신경망, 활성화 함수, MLP, CNN, RNN, Transformer |
| 1.4 | [GPT 개념](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/1%20%EC%9D%B8%EA%B3%B5%EC%A7%80%EB%8A%A5%20%EA%B8%B0%EB%B3%B8/1%204%20GPT%20%EA%B0%9C%EB%85%90%20%28kes%29%2023be5fc43e208077a911e52ad4c115d3.md) | NLP, Transformer, Pretraining, Fine-tuning, RLHF |
| 1.5 | [머신러닝 학습 요약](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/1%20%EC%9D%B8%EA%B3%B5%EC%A7%80%EB%8A%A5%20%EA%B8%B0%EB%B3%B8/1%205%20%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D%20%ED%95%99%EC%8A%B5%20%EC%9A%94%EC%95%BD%20247e5fc43e208019a838cc4487dfc4f6.md) | 비정형→수치 변환, 벡터, 손실 함수, 경사하강법 |

**부속 자료:**

- 1.1 하위 — 벡터, 벡터DB, 임베딩 모델, RAG, XAI, 과적합, 클러스터링, 랜덤포레스트, LLM 내부 지식 저장
- 1.2 하위 — 선형회귀, 모델학습, 정규화, 교차검증, 차원축소, 결측값처리, 범주형 인코딩, 정규화/표준화
- 1.3 하위 — 활성화 함수, 파라미터/하이퍼파라미터, 3차원 데이터 예시
- 1.4 하위 — GPT 상세 (NLP, Transformer, LangChain, 웹검색 동작)

### 2단계: 머신러닝/딥러닝 비교

- [머신러닝/딥러닝 차이](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/2%20%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D%20%EB%94%A5%EB%9F%AC%EB%8B%9D%20%EC%B0%A8%EC%9D%B4%20231e5fc43e2080a39ea6cd0994d70044.md) — 선형/비선형 구조, 함수 근사, 벡터/행렬 연산 차이

### 3단계: 머신러닝 상세

- [머신러닝 상세](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/3%20%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D%20%EC%83%81%EC%84%B8%20230e5fc43e2080fb9cd5c2931f06d7ea.md) — 회귀 vs 분류, 비지도학습(군집화, 차원축소, 이상탐지), 강화학습
- [선형 회귀와 손실함수](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/3%20%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D%20%EC%83%81%EC%84%B8/%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D%20%EC%84%A0%ED%98%95%20%ED%9A%8C%EA%B7%80%28%EC%86%90%EC%8B%A4%ED%95%A8%EC%88%98%29%20238e5fc43e2080a59e50e7bd8f0d551d.md) — θ 조정 원리, 경사하강법, 하이퍼파라미터

### 4단계: 딥러닝 상세

- [딥러닝 상세](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/4%20%EB%94%A5%EB%9F%AC%EB%8B%9D%20%EC%83%81%EC%84%B8%2023be5fc43e2081178330d87a6a35e779.md) — 수식 설명, MLP/CNN/RNN/Transformer 아키텍처
- 하위 — 뉴런, 퍼셉트론, 사과 벡터와 퍼셉트론의 관계

### 5단계: GPT 상세

- [GPT 상세](AI%20%EA%B5%90%EC%9C%A1%20%EC%9E%90%EB%A3%8C/5%20GPT%20%EC%83%81%EC%84%B8%20230e5fc43e20804fb14dc11c960b7151.md) — NLP, Transformer, LangChain, GPT 웹검색 동작

---

## 2. AI 심화과정

약 2.5개월간 진행된 실습 중심 심화 교육 과정입니다.

- [심화과정 개요](AI%20%EC%8B%AC%ED%99%94%EA%B3%BC%EC%A0%95%20270e5fc43e208009add9f89d31f52506.md) — 교육 계획, 참여자, 학습 과정

### 주차별 교육

| 주차 | 주제 | 설명 내용 |
|------|------|----------|
| **1주** | AI 기초·개발 환경 | 패턴 학습, numpy/pandas, 데이터 정제 / Vector, Matrix, Tensor, Titanic 예측 |
| **2~3주** | 데이터셋·회귀·PCA | 데이터셋 관리, Linear Regression, PCA, MLP, Semi-structured Data |
| **4주** | 패턴인식·손실함수 | 지도학습 출력층, 손실 함수 설계, 분류 vs 회귀 |
| **6주** | CNN | CNN 모델 활용, 지역적 상관성, 1D/3D CNN, 이미지 처리 용어 |
| **7주** | RNN·프로젝트 | 시퀀스 데이터, MLP 한계, RNN 필요성 / 팀별 주제 선정 |

### 발표

- [1차 발표](AI%20%EC%8B%AC%ED%99%94%EA%B3%BC%EC%A0%95/1%EC%B0%A8%20%EB%B0%9C%ED%91%9C%202c5e5fc43e208054ab36fcbe9dcba906.md) — 문서 분류, 이미지 전처리, 기후변화 질병 예측
- [심화과정 최종 발표](AI%20%EC%8B%AC%ED%99%94%EA%B3%BC%EC%A0%95/%EC%8B%AC%ED%99%94%EA%B3%BC%EC%A0%95%20%EB%B0%9C%ED%91%9C%202e1e5fc43e20809cbd36ed00991e180f.md)

---

## 3. 세미나 / 단기 교육

- [AI 6시간 속성 교육](AI%206%EC%8B%9C%EA%B0%84%202dce5fc43e20805c8f48e0146fc26981.md) — Linear Regression → Gradient Descent → MLP → CNN → RNN → Transformer → LLM & RAG
- [MLflow로 하는 RAG 평가 (웨비나)](MLflow%EB%A1%9C%20%ED%95%98%EB%8A%94%20RAG%20%ED%8F%89%EA%B0%80%28%EC%9B%A8%EB%B9%84%EB%82%98%29%20272e5fc43e20805880f4d7d8e3b64d0a.md) — PDF chunk 분할, 데이터프레임 구성, MLflow 평가 테이블

---

## 4. 기타

- [AI학습 메모](AI%ED%95%99%EC%8A%B5%201c8e5fc43e2080568c8be1014139d580.md) — 딥러닝/머신러닝과 LLM 차이, 벡터DB 활용 방식

---

> 각 항목의 상세 내용은 해당 .md 파일을 직접 열어 확인하세요.  
> 하위 폴더의 부속 자료도 함께 참조하면 더욱 깊이 있는 학습이 가능합니다.
