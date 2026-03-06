# 모델학습

### 1. 손실함수 (Loss)

- **목적:** 모델 예측값과 실제값 간 차이 수치화 → 학습 목표
- **종류:**
    - **MSE (Mean Squared Error):**n1∑(ypred−ytrue)2
        
        1n∑(ypred−ytrue)2\frac{1}{n} \sum (y_{pred} - y_{true})^2
        
        회귀 문제에서 주로 사용, 큰 오차에 더 큰 페널티
        
    - **Cross-Entropy:**−∑ytruelog(ypred)
        
        분류 문제에서 확률 분포 차이 측정
        
        −∑ytruelog⁡(ypred)-\sum y_{true} \log(y_{pred})
        
        확률 기반 예측에 적합, 이진/다중 분류 모두 사용
        

---

### 2. 최적화 (Optimization)

- **목적:** 손실함수를 최소화하는 모델 파라미터 탐색
- **주요 알고리즘:**
    - **SGD (Stochastic Gradient Descent):**
        
        미니배치 단위로 경사 계산, 빠르지만 진동 가능
        
    - **Adam:**
        
        모멘텀 + RMSProp 결합, 학습률 자동 조정, 빠르고 안정적
        
    - **RMSProp:**
        
        학습률을 최근 기울기의 제곱 평균으로 조정, 불안정한 경사를 완화
        
        ![image.png](../../../ai-advanced-course/week4-notes/image.png)
        
        ![image.png](../../../ai-advanced-course/week2-notes/Linear%20Regression/image%201.png)
        

---

### 3. 정규화 (Regularization)

- **목적:** 모델 복잡도 제어 → 과적합 감소
- **기법:**
    - **L1 (Lasso):**
        
        가중치 절대값 합을 벌점으로 부여 → 일부 가중치를 0으로 만들어 변수 선택 효과
        
    - **L2 (Ridge):**
        
        가중치 제곱합을 벌점으로 부여 → 모든 가중치를 작게 유지, 과적합 완화
        

---

### 4. 과적합 방지 (Overfitting Prevention)

- **교차검증 (Cross-Validation):**
    
    데이터를 여러 폴드로 나누어 반복 학습/평가 → 일반화 성능 측정
    
- **Dropout:**
    
    학습 시 임의 뉴런을 꺼서 의존성 줄임 → 다양한 모델 앙상블 효과
    
- **Early Stopping:**
    
    검증 성능이 더 이상 개선되지 않을 때 학습 중단 → 과적합 방지