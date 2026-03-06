# 머신러닝 선형 회귀(손실함수)

- *회귀 모델에서의 θ(세타)**는 모델이 학습을 통해 찾아내야 하는 **모델 파라미터(가중치)**입니다.

이 값은 **예측값 y^**이 실제값 y와 최대한 가깝도록 조정합니다.

---

## 🔧 θ 조정 원리: **손실 최소화 (Loss Minimization)**

### ✅ 기본 구조

예측 함수:

y^=f(x;θ)

목표:

θ∗=arg⁡min⁡θL(y,y^)

- L\mathcal{L}L: 손실 함수 (Loss function)
- θ: 조정해야 할 파라미터 (가중치, 편향 등)

---

## 💡 1. 손실 함수 (Loss Function)

회귀에서는 보통 **예측값과 실제값의 차이**를 손실로 정의합니다.

### 🔹 평균 제곱 오차 (MSE)

![image.png](ml-linear-regression-loss/image.png)

- **오차가 클수록 손실이 커짐**
- 연속적인 값 예측에 가장 일반적으로 사용됨

---

## 💡 2. 경사 하강법 (Gradient Descent)

손실 함수 L(θ)를 최소화하기 위해,

**미분을 사용해서 θ를 반복적으로 갱신**하는 알고리즘입니다.

### 🔹 파라미터 업데이트 공식:

![image.png](ml-linear-regression-loss/image%201.png)

---

## 📘 예: 선형 회귀의 θ 조정 절차

### 모델 식:

![image.png](ml-linear-regression-loss/image%202.png)

### 손실 함수:

![image.png](ml-linear-regression-loss/image%203.png)

### 파라미터 업데이트:

![image.png](ml-linear-regression-loss/image%204.png)

---

## 🔁 전체 학습 흐름 (요약)

1. **초기화**: θ(w, b)를 랜덤 또는 0으로 설정
2. **예측**: y^=f(x;θ)
3. **손실 계산**: L(y,y^)
4. **기울기 계산**: ∇θL
5. **θ 갱신**: 경사하강법으로 θ 업데이트
6. **반복**: 손실이 최소화될 때까지 반복

---

## ✅ 직접 구현 예시 (파이썬 + Numpy)

```python
python
복사편집
import numpy as np

# 샘플 데이터
X = np.array([1, 2, 3, 4, 5])
y = np.array([3, 5, 7, 9, 11])  # y = 2x + 1

# 초기화
w = 0.0
b = 0.0
lr = 0.01
epochs = 1000

for epoch in range(epochs):
    y_pred = w * X + b
    error = y - y_pred

    # MSE 기준 기울기 계산
    w_grad = -2 * np.mean(X * error)
    b_grad = -2 * np.mean(error)

    # 파라미터 갱신
    w -= lr * w_grad
    b -= lr * b_grad

# 결과 확인
print(f"학습된 w: {w:.2f}, b: {b:.2f}")  # 거의 2, 1에 가까워짐

```

---

## 🧠 한 줄 요약

> θ는 손실 함수가 최소가 되도록 경사하강법 등 최적화 기법을 이용해 반복적으로 갱신됩니다.
> 

[경사하강법에 따른 θ 조정 방법 (편미분, 기울기 구하는 방법에 대해서 추가 학습 및 작성필요)](%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D%20%EC%84%A0%ED%98%95%20%ED%9A%8C%EA%B7%80(%EC%86%90%EC%8B%A4%ED%95%A8%EC%88%98)/%EA%B2%BD%EC%82%AC%ED%95%98%EA%B0%95%EB%B2%95%EC%97%90%20%EB%94%B0%EB%A5%B8%20%CE%B8%20%EC%A1%B0%EC%A0%95%20%EB%B0%A9%EB%B2%95%20(%ED%8E%B8%EB%AF%B8%EB%B6%84,%20%EA%B8%B0%EC%9A%B8%EA%B8%B0%20%EA%B5%AC%ED%95%98%EB%8A%94%20%EB%B0%A9%EB%B2%95%EC%97%90%20%EB%8C%80%ED%95%B4%EC%84%9C%20%EC%B6%94%EA%B0%80%20%ED%95%99%EC%8A%B5%20%EB%B0%8F%20%EC%9E%91%EC%84%B1.md)