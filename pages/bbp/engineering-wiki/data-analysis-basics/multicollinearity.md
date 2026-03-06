# 다중공선성

소유자: WANSOO KIM
최종 편집 일시: 2024년 10월 22일 오전 10:13

### 1. **변수 제거**

상관관계가 높은 변수 중 하나를 제거하는 방법이 일반적입니다. 모델의 성능에 큰 영향을 미치지 않는 변수를 제거하는 것이 좋습니다.

### 2. **차원 축소 (Principal Component Analysis, PCA)**

PCA와 같은 차원 축소 기법을 사용하여 상관관계가 있는 여러 변수들을 소수의 주성분으로 변환해 다중공선성을 해결할 수 있습니다.

```python
python
코드 복사
from sklearn.decomposition import PCA

# PCA 모델 적용
pca = PCA(n_components=2)  # 2개의 주성분으로 차원 축소
X_pca = pca.fit_transform(X)

```

### 3. **정규화 및 Lasso 회귀**

다중공선성을 해결하기 위해 Lasso 회귀(정규화 회귀)를 사용할 수 있습니다. Lasso 회귀는 패널티 항을 추가하여 불필요한 변수들의 계수를 0으로 만들어줍니다.

```python
python
코드 복사
from sklearn.linear_model import Lasso

# Lasso 회귀 모델 생성 및 학습
model = Lasso(alpha=0.1)
model.fit(X, y)

```

### 요약

- **다중공선성**은 독립 변수 간의 높은 상관관계로 인해 회귀 분석 결과에 문제를 일으킵니다.
- **VIF**와 **상관계수 행렬**을 통해 다중공선성을 확인할 수 있습니다.
- 해결 방법으로는 **변수 제거**, **차원 축소**, **정규화 회귀** 등이 있습니다.

다중공선성을 해결함으로써 모델의 성능을 개선하고 해석 가능성을 높일 수 있습니다.