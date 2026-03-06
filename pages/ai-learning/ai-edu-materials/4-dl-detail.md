# 4. 딥러닝 상세

# ✅ 1. 딥러닝 수식 설명 (수학적 정의)

## 🔹 1.1 기본 구성: 다층 [퍼셉트론](4-dl-detail/apple-vector-perceptron.md) (MLP)

### 1개 층의 계산

**입력 x ∈ ℝⁿ, 가중치 W ∈ ℝ^{m×n}, 편향 b ∈ ℝ^m, 출력 z ∈ ℝ^m**

```
ini
복사편집
z = W · x + b      ← 선형 변환
a = f(z)           ← 비선형 함수 (ReLU, Sigmoid 등)

```

### 여러 층 연결 시

```
text
복사편집
a₁ = f₁(W₁ · x + b₁)
a₂ = f₂(W₂ · a₁ + b₂)
...
ŷ = fₖ(Wₖ · aₖ₋₁ + bₖ)

```

이 전체가 딥러닝 모델 f(x; θ)이며, θ = {W, b}는 학습할 파라미터입니다.

---

## 🔹 1.2 손실 함수 (Loss Function)

### 예: 이진 분류 - 로지스틱 회귀 (Binary Cross Entropy)

L(y,y^)=−[y⋅log(y^)+(1−y)⋅log(1−y^)]L(y, ŷ) = -[y·log(ŷ) + (1 - y)·log(1 - ŷ)]

L(y,y^)=−[y⋅log(y^)+(1−y)⋅log(1−y^)]

### 예: 회귀 - 평균제곱오차 (MSE)

L(y,y^)=(1/n)⋅Σ(yi−y^i)2L(y, ŷ) = (1/n) · Σ (yᵢ - ŷᵢ)²

L(y,y^)=(1/n)⋅Σ(yi−y^i)2

---

## 🔹 1.3 역전파 (Backpropagation)

- 목적: 손실 함수 L을 줄이는 방향으로 파라미터를 갱신

> 가중치 W에 대한 미분:
> 

∂L/∂W=∂L/∂a⋅∂a/∂z⋅∂z/∂W∂L/∂W = ∂L/∂a · ∂a/∂z · ∂z/∂W

∂L/∂W=∂L/∂a⋅∂a/∂z⋅∂z/∂W

- 이걸 체인룰로 **모든 층을 거꾸로 전달**하면서 파라미터 업데이트
    
    (계산 그래프 자동 미분 → PyTorch, TensorFlow 사용)
    

---

## 🔹 1.4 파라미터 업데이트

> 경사 하강법 (Gradient Descent)
> 

W←W−η⋅∂L/∂Wb←b−η⋅∂L/∂bW ← W - η · ∂L/∂W  
b ← b - η · ∂L/∂b

W←W−η⋅∂L/∂Wb←b−η⋅∂L/∂b

- η: 학습률(learning rate)

---

# ✅ 2. 딥러닝 구조별 아키텍처 시각화

---

## 🧠 (1) MLP (다층 퍼셉트론)

```
text
복사편집
Input → [Dense Layer] → [ReLU] → [Dense Layer] → Output

```

```
scss
복사편집
    x1 ─┬────────────┐
    x2 ─┤ Dense(128) ├─> ReLU ─┬─> Dense(1) ─> ŷ
    x3 ─┘                    ┌┴┐
                             ...

```

- 모든 입력 노드가 모든 출력 노드와 연결 → Fully Connected (Dense)

---

## 🧠 (2) CNN (합성곱 신경망)

```
text
복사편집
Input Image → Conv → ReLU → Pooling → Conv → ReLU → Pooling → FC → Output

```

```
scss
복사편집
[이미지 32x32]
   ↓ Conv(3x3)
[특징맵 30x30]
   ↓ ReLU
   ↓ MaxPool(2x2)
[15x15]
   ↓ Conv(3x3)
   ↓ ReLU
   ↓ MaxPool
   ↓ Flatten
   ↓ Dense → Softmax

```

- 이미지의 공간 구조를 유지하면서 지역 특징을 추출
- 필터(커널)로 특징 맵 생성 → 크기를 줄이기 위해 Pooling 사용

---

## 🧠 (3) RNN (순환 신경망)

```
₁ ──▶ h₁ ─▶
      ▲    │
x₂ ──▶ h₂ ─▶
      ▲    │
x₃ ──▶ h₃ ─▶ … ─▶ ŷ

```

- 입력이 순차적(문장, 시계열 등)
- 각 시점(t)의 출력을 다음 시점으로 전달하며 상태 유지

---

## 🧠 (4) Transformer (예: GPT, BERT)

```
text
복사편집
Input Tokens → Positional Encoding
       ↓
  ┌──────────────┐
  │ Multi-Head   │
  │ Self-Attention│
  └──────────────┘
       ↓
  Feed Forward → Output

```

- 모든 단어가 서로를 **동시에 참조(Self-Attention)**
- 병렬 처리 가능
- GPT, BERT, T5 모두 이 구조 기반

---

# ✅ 정리

| 개념 | 수식 또는 구조 | 핵심 |
| --- | --- | --- |
| 학습 | `f(x) ≈ y` | 파라미터를 조정해 예측값 생성 |
| 손실함수 | `MSE`, `Cross-Entropy` | 정답과 예측값의 차이 |
| 역전파 | `∂L/∂W` | 손실을 줄이기 위한 기울기 계산 |
| 구조 | MLP, CNN, RNN, Transformer | 데이터 유형에 맞게 구조 선택 |

[퍼셉트론](4-dl-detail/apple-vector-perceptron.md)

[뉴런](4-dl-detail/neuron.md)

[사과 벡터와 퍼셉트론의 관계](4-dl-detail/apple-vector-perceptron.md)