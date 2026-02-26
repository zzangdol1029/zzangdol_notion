# 1.5 머신러닝 학습 요약

## ✅ 1. 비정형 데이터를 수치형으로 변환

비정형 데이터는 아래와 같이 종류별로 처리합니다:

| 데이터 유형 | 예시 | 처리 방법 |
| --- | --- | --- |
| 텍스트 (Text) | "좋아요", "별로예요" | 임베딩, TF-IDF, 원핫인코딩 등 |
| 이미지 (Image) | 고양이 사진 | 픽셀값, CNN 특징 추출 |
| 오디오 (Audio) | 음성 파일 | MFCC, Spectrogram 등 |
| 문서 (Document) | 뉴스 기사 | 텍스트 벡터화 |
| 카테고리 (범주형) | 지역: 서울/부산/대전 | 원-핫 인코딩, 임베딩 |
| 날짜/시간 | 2025-08-06 12:00 | 숫자 (요일, 시간, 간격 등) |

## ✅ 2. 벡터로 정리 (Feature Vector)

모든 비정형 데이터는 전처리를 통해 **숫자들의 벡터(x₁, x₂, x₃, …)** 형태로 바뀝니다.

예:

텍스트 "좋아요" → `[0.1, 0.8, 0.05]`

이미지 → `[120, 140, 130, ..., 255]` (픽셀)

---

## ✅ 3. 수식에 대입

이제 다음과 같이 수식에 적용할 수 있습니다.

```
CopyEdit
ŷ = w1·x1 + w2·x2 + ... + wn·xn + b

```

이 수식에서:

- `x1, x2, ..., xn`: 전처리한 데이터 (숫자 벡터)
- `w1, w2, ..., wn`: 학습 중에 찾을 파라미터
- `b`: 편향값
- `ŷ`: 예측 결과 (예: 가격, 확률, 클래스 등)

---

## ✅ 4. 최적의 w, b 찾기

이제 손실함수(loss)를 정의하고 경사하강법을 통해 w와 b를 최적화합니다.

### 예:

L(w,b)=1/2∗(y−y^)2=1/2∗(y−(w⋅x+b))2

L(w,b)=1/2∗(y−y^)2=1/2∗(y−(w⋅x+b))2

- 실제값 y와 예측값 ŷ의 차이를 줄이는 방향으로 w, b 조정
- 이 과정에서 **편미분과 벡터의 기울기 방향**을 사용

*# 1. 예시 데이터*

x = 2.0     *# 입력값*

y = 8.0     *# 실제값*

*# 2. 초기값 설정*

w = 0.0     *# 가중치 초기값*

b = 0.0     *# 편향 초기값*

lr = 0.01   *# 학습률(learning rate)*

epochs = 100  *# 반복 횟수*

*# 3. 경사하강법 반복*

for i in range(epochs):

y_pred = w * x + b                  *# 예측값*

loss = 0.5 * (y - y_pred)**2        *# 손실함수*

grad_w = -(y - y_pred) * x          *# w에 대한 편미분*

grad_b = -(y - y_pred)              *# b에 대한 편미분*

*# 4. 매개변수 업데이트*

w = w - lr * grad_w

b = b - lr * grad_b

*# 5. 10회마다 중간 결과 출력*

if i % 10 == 0:

print(f"Epoch {i}, Loss: {loss:.4f}, w: {w:.4f}, b: {b:.4f}")

print(f"최종 가중치 w: {w:.4f}, 편향 b: {b:.4f}")

## **1. 경사하강법 외의 최적화 알고리즘**

**기본적인 경사하강법 외에 많이 사용되는 대표적인 최적화 방법:**

- **Stochastic Gradient Descent (SGD)**
    
    일부 데이터(미니배치)를 뽑아서 파라미터를 한 번에 조금씩 업데이트합니다.
    
- **Momentum**
    
    이전 기울기를 참고하여 관성 효과로 최적점에 더 빠르게 근접합니다.
    
- **RMSProp**
    
    각 파라미터별로 학습률을 다르게 조절해, 흔들림을 줄입니다.
    
- **Adam (Adaptive Moment Estimation)**
    
    Momentum과 RMSProp의 장점을 결합, 가장 널리 쓰이는 알고리즘입니다.
    
- **Nonlinear Conjugate Gradient, L-BFGS, Levenberg-Marquardt**
    
    2차 미분(헤세 행렬) 또는 근사 정보를 활용해서 수렴을 빠르게 합니다.
    
- **Simulated Annealing, Particle Swarm Optimization, Genetic Algorithms**
    
    경사(미분)정보 없이도 전체 공간을 탐색하며 최적해를 찾아갑니다. 비선형·복잡한 문제에서도 사용됨.
    
- **Quadratic Programming**
    
    목적함수가 2차 함수이고 제약조건이 있을 때 사용하는 특수한 최적화 기법입니다.
    

## **2. 평균제곱오차(MSE) 외 손실 함수 종류**

**머신러닝/딥러닝에서 자주 쓰이는 손실 함수 종류:**

- **Mean Squared Error (MSE, L2 Loss):**
    
    제곱 오차의 평균. 일반 회귀 문제 기준.
    
- **Mean Absolute Error (MAE, L1 Loss):**
    
    절대값 오차의 평균. 이상치(outlier)에 강하며 해석적으로 단순함.
    
- **Huber Loss:**
    
    MSE와 MAE의 장점 결합. 오차가 작을 땐 제곱, 클 땐 절댓값으로 처리.
    
- **Log-Cosh Loss:**
    
    오차의 쌍곡선 코사인 로그값 평균. MAE와 유사하지만 미분 가능성이 더 좋음.
    
- **Quantile Loss:**
    
    특정 분위수 예측에 특화된 손실 함수.
    
- **Mean Squared Logarithmic Error (MSLE):**
    
    로그값을 취한 후 예측 오차의 제곱 평균. 값의 크기 차가 클 때 주로 사용됨.
    
- **Cross Entropy Loss (Log Loss):**
    
    분류(classification) 문제에 사용, 확률값을 직접 비교함.
    
- **Likelihood Loss:**
    
    확률 기반 모델에서 모델의 예측 확률을 최대화하는 방향으로 손실을 정의함.