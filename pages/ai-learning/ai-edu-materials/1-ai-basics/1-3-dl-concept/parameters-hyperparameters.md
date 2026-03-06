# 파라미터, 하이퍼파라미터

- **파라미터 (Parameters)**
    - 모델이 학습 과정에서 데이터로부터 직접 학습하는 값
    - 예: 선형회귀의 가중치(weight), 딥러닝의 뉴런 가중치와 편향(bias)
    - 최적화 대상, 학습 결과에 따라 자동 조정됨
- [**하이퍼파라미터](parameters-hyperparameters/hyperparameters.md) (Hyperparameters)**
    - 학습 전에 사람이 설정하는 값, 모델 구조나 학습 방식에 영향
    - 예: 학습률(learning rate), 은닉층 개수, 배치 크기(batch size), 에폭(epoch) 수, 정규화 강도 등
    - 모델 성능과 학습 효율에 큰 영향 → 실험과 튜닝 필요

딥러닝이 더 복잡해서 하이퍼파라미터 종류와 영향이 더 다양할 뿐, 기본 개념은 동일

### ✅ 파라미터 vs 하이퍼파라미터 비교

| 항목 | 파라미터 | 하이퍼파라미터 |
| --- | --- | --- |
| 설정 주체 | 모델이 학습을 통해 결정 | 사용자가 사전에 설정 |
| 예시 | weight, bias | learning rate, batch size |
| 역할 | 입력 → 출력 맵핑 결정 | 학습 방식, 모델 구조 조절 |

**하이퍼파라미터는 모델 학습 방법을 외부에서 조정하는 설정값**

입니다.

모델의 성능과 학습 속도에 매우 큰 영향을 미칩니다.

### 1. **단일 선형 회귀**

- 모델: 𝑦 = 𝑤𝑥 + 𝑏
- 파라미터 수:
    - **가중치(w)** 1개
    - **편향(b)** 1개
        
        ➜ 총 **2개**
        

### 2. **Dense Layer (Fully Connected Layer)**

입력 노드 128개 → 출력 노드 64개

- 가중치: 128 × 64 = 8,192
- 편향: 64
    
    ➜ 총 파라미터 수: **8,256개**
    

![image.png](../../../ai-advanced-course/week4-notes/image.png)

[하이퍼파라미터](parameters-hyperparameters/hyperparameters.md)