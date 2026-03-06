# Google Colab 소스 설명

## 1️⃣ Epoch

- 정의: **전체 학습 데이터셋을 한 번 모두 학습하는 주기**
- 영향:
    - **너무 작으면**: 모델이 충분히 학습되지 않아 **언더피팅** 발생
    - **너무 크면**: 모델이 훈련 데이터에 과적합(**overfitting**)될 수 있음
    - 일반적으로 validation loss를 보고 적절한 epoch 수를 결정 (early stopping 사용 가능)

---

## 2️⃣ Batch size

- 정의: **한 번에 모델에 입력되는 데이터 샘플 수**
- 영향:
    1. **메모리 사용량**
        - 큰 batch → GPU 메모리 많이 필요
        - 작은 batch → 메모리 부담 적음
    2. **학습 안정성 및 속도**
        - 작은 batch → **노이즈가 큰 gradient** → 학습이 불안정하지만 **일반화 성능이 좋음**
        - 큰 batch → gradient가 안정적 → 빠른 수렴 가능, 하지만 **지역 최소값에 머무를 가능성 증가**
    3. **학습 속도**
        - GPU 활용 효율은 **배치가 크면 클수록 좋음** (단, 메모리 한계 내)

---

## 3️⃣ Epoch × Batch size 상호작용

- **작은 batch + 많은 epoch** → noisy gradient 반복 → 일반화 잘 됨
- **큰 batch + 적은 epoch** → 빠르게 수렴, 하지만 과적합 가능성 ↑
- **실무 팁**: batch size를 GPU 메모리 한계까지 크게 하고, learning rate를 batch size에 맞춰 조정(LR scaling)

---

즉, **batch size는 학습 안정성과 속도**, **epoch은 학습 정도와 과적합 위험**에 직접적인 영향을 줍니다.