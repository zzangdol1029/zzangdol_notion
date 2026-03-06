# 머신러닝 개념

소유자: WANSOO KIM
최종 편집 일시: 2025년 7월 30일 오후 1:05

# 📌 1. 머신러닝(Machine Learning, ML) 개념

> 머신러닝은 데이터로부터 학습하고 스스로 개선하는 알고리즘입니다.
> 
- **기본 원리**: 입력 데이터(X)와 결과(Y)의 관계를 찾아내는 함수 `f: X → Y` 를 자동으로 학습
- **목표**: 보지 못한 데이터에 대해서도 일반화된 예측 가능

---

# 📌 2. 머신러닝의 학습 방식 분류

## 2.1 지도학습 (Supervised Learning)

> 입력과 정답(Label)이 모두 있는 데이터로 학습
> 
- **예시**: 스팸 메일 분류, 손글씨 인식, 주가 예측
- **목표**: 입력 → 원하는 출력으로 매핑하는 함수 학습

**대표 알고리즘**

- 회귀 (Regression): 선형회귀, 릿지, 라쏘, SVR
- 분류 (Classification): 로지스틱 회귀, SVM, 나이브 베이즈, 결정 트리, 랜덤 포레스트, XGBoost

---

## 2.2 비지도학습 (Unsupervised Learning)

> 정답 없이 데이터의 패턴, 군집, 구조를 파악
> 
- **예시**: 고객 세분화, 이상 탐지, 차원 축소
- **목표**: 데이터의 내재된 구조 파악

**대표 알고리즘**

- 군집화: K-means, DBSCAN, 계층적 군집
- 차원 축소: PCA, t-SNE, UMAP
- 이상 탐지: Isolation Forest, One-class SVM

---

## 2.3 준지도학습 (Semi-Supervised Learning)

> 소량의 라벨 + 다량의 비라벨 데이터로 학습
> 
- **활용 예**: 라벨링 비용이 큰 경우
- **기법**: Self-training, Pseudo-labeling, Label Propagation

---

## 2.4 강화학습 (Reinforcement Learning)

> 환경과의 상호작용을 통해 보상을 최대화하는 행동을 학습
> 
- **요소**:
    - 상태(state), 행동(action), 보상(reward), 정책(policy), 가치(value)
- **알고리즘**: Q-learning, DQN, PPO, A3C 등

---

# 📌 3. 학습 알고리즘 분류

| 범주 | 알고리즘 | 설명 |
| --- | --- | --- |
| 선형 모델 | 선형 회귀, 로지스틱 회귀 | 빠르고 해석력 좋음 |
| 결정기반 | 결정 트리, 랜덤 포레스트 | 비선형 문제에 강함 |
| 커널기반 | SVM, 커널 PCA | 고차원 문제 처리 |
| 앙상블 | Gradient Boosting, XGBoost | 여러 모델 결합으로 성능 극대화 |
| 확률 기반 | 나이브 베이즈, HMM | 확률 분포 추정 |
| 인스턴스 기반 | K-NN | 거리 기반 유사성 측정 |
| 신경망 | MLP, CNN, RNN | 비선형 복잡도 처리 가능 |

---

# 📌 4. 학습 과정 및 핵심 개념

### 4.1 데이터 전처리

- 정규화/표준화
- 결측값 처리
- 범주형 인코딩 (One-hot, Label Encoding)
- 차원 축소 (PCA 등)

### 4.2 모델 학습

- 손실함수(loss): MSE, Cross-Entropy
- 최적화(Optimization): 경사하강법(SGD), Adam, RMSProp
- 정규화(Regularization): L1, L2
- 과적합 방지: 교차검증, Dropout, Early Stopping

### 4.3 성능 평가

- 회귀: MAE, RMSE, R²
- 분류: Accuracy, Precision, Recall, F1, AUC-ROC
- 교차검증: K-Fold, Stratified K-Fold

---

# 📌 5. 필터(Filter) 및 피처 선택 기법

### 5.1 필터 방식 (Filter-based Feature Selection)

- 분산 임계값 (Variance Threshold)
- 카이제곱 검정 (Chi²)
- 상호 정보량 (Mutual Information)
- 피어슨 상관계수

### 5.2 래퍼 방식 (Wrapper)

- Recursive Feature Elimination (RFE)
- Forward/Backward Selection

### 5.3 임베디드 방식

- Lasso (L1)
- 트리 기반 모델의 feature importance

---

# 📌 6. 실전 적용 흐름

```
text
복사편집
1. 문제 정의: 분류? 회귀?
2. 데이터 수집 및 전처리
3. 특징 추출 및 선택
4. 모델 선택 및 학습
5. 성능 평가 및 튜닝
6. 배포 및 모니터링
```

---

# 📌 7. 머신러닝 주요 라이브러리 및 프레임워크

| 언어 | 라이브러리 | 용도 |
| --- | --- | --- |
| Python | Scikit-learn | 대부분 ML 알고리즘 제공 |
| Python | XGBoost, LightGBM, CatBoost | 고성능 부스팅 |
| Python | TensorFlow, PyTorch | 딥러닝 및 커스텀 모델 |
| R | caret, mlr | 통계 기반 ML |
| C++ | dlib | 임베디드, 얼굴 인식 |

---

# 📌 8. 대표적인 머신러닝 응용 사례

| 분야 | 예시 |
| --- | --- |
| 금융 | 신용점수 예측, 이상 거래 탐지 |
| 제조 | 품질 예측, 예지보전 |
| 마케팅 | 고객 세분화, 개인화 추천 |
| 헬스케어 | 질병 진단, 유전체 분석 |
| NLP | 스팸 분류, 감성 분석 |