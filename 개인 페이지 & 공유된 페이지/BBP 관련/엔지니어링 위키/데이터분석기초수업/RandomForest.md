# RandomForest

소유자: WANSOO KIM
최종 편집 일시: 2024년 10월 21일 오후 6:03

- *랜덤 포레스트(Random Forest)**는 **앙상블 학습** 기법 중 하나로, 다수의 **의사결정 트리(Decision Tree)**를 결합하여 예측을 수행하는 강력한 **머신러닝 알고리즘**입니다. 이는 주로 **분류(Classification)**와 **회귀(Regression)** 문제에서 사용되며, 여러 개의 트리를 훈련시켜 그 결과를 결합하여 보다 안정적이고 정확한 예측을 제공합니다.

### 1. **랜덤 포레스트의 개념**

랜덤 포레스트는 **다수의 의사결정 트리를 훈련**하여 그 결과를 **앙상블(ensemble)**하는 방법입니다. 이 방법은 개별 트리가 가진 단점을 보완하고, **과적합(overfitting)** 문제를 줄여 더 좋은 예측 성능을 보입니다.

- **의사결정 트리(Decision Tree)**: 데이터의 특징을 기준으로 데이터를 분할하고, 각 분할에서 최종적으로 예측하는 간단한 모델입니다. 그러나 단일 트리는 훈련 데이터에 **과적합**되는 경향이 있습니다.
- **앙상블(Ensemble)**: 여러 개의 모델을 결합하여 **성능을 개선**하는 방법으로, 각각의 모델이 내리는 결정을 **투표**하거나, **평균**을 내어 최종 결정을 만듭니다.

### 2. **랜덤 포레스트의 작동 원리**

랜덤 포레스트는 다음과 같은 과정으로 작동합니다:

1. **데이터 샘플링**:
    - 훈련 데이터를 무작위로 여러 **부트스트랩 샘플**로 나눕니다. 즉, 원본 데이터에서 **중복을 허용**하여 무작위로 샘플을 생성합니다.
2. **결정 트리 학습**:
    - 각 부트스트랩 샘플을 사용하여 **결정 트리**를 학습시킵니다. 트리를 학습할 때, 각 노드에서 데이터의 모든 특징을 사용하지 않고, **특징의 일부**를 무작위로 선택하여 분할을 수행합니다. 이는 트리들이 서로 **독립적으로** 학습하도록 만듭니다.
3. **앙상블**:
    - 분류 문제에서는 각 트리의 **예측 결과를 투표**하여 다수결에 따라 최종 예측을 결정합니다.
    - 회귀 문제에서는 각 트리의 **예측값을 평균**하여 최종 예측을 결정합니다.

이 방식은 개별 트리의 약점을 보완하고, 서로 다른 트리들의 예측을 결합해 더욱 강력한 모델을 만들어냅니다.

### 3. **랜덤 포레스트의 장점**

1. **과적합 방지**:
    - 랜덤 포레스트는 개별 트리의 과적합을 줄여줍니다. 여러 트리가 다른 부분에 집중하게 되어, 전체적인 예측 성능이 개선됩니다.
2. **고성능**:
    - 다수의 트리가 결합되면서 모델의 예측 성능이 향상되며, **분류 및 회귀 문제**에서 매우 좋은 성능을 보입니다.
3. **자동으로 변수 중요도 계산**:
    - 랜덤 포레스트는 각 특징(변수)이 예측에 얼마나 중요한지 자동으로 계산할 수 있습니다. 이를 통해 **특징 중요도(feature importance)**를 알 수 있습니다.
4. **강력한 일반화 성능**:
    - 무작위로 여러 트리를 학습하는 방식이므로, 훈련 데이터에 대해 과적합되지 않고 **일반화 능력**이 뛰어납니다.

### 4. **랜덤 포레스트의 단점**

1. **느린 예측**:
    - 다수의 트리를 사용하기 때문에, 예측 시간이 단일 결정 트리보다 느릴 수 있습니다. 특히 많은 트리를 사용하는 경우 예측 속도가 느려질 수 있습니다.
2. **해석 어려움**:
    - 단일 결정 트리는 직관적이고 해석이 쉬운 반면, 랜덤 포레스트는 여러 트리가 결합된 모델이므로 해석이 어렵습니다.
3. **메모리 사용량**:
    - 다수의 트리를 학습하므로 메모리 사용량이 클 수 있습니다. 특히 데이터셋이 크고 트리의 개수가 많을 경우 메모리 사용이 증가합니다.

### 5. **랜덤 포레스트의 구현 (Python)**

`scikit-learn` 라이브러리를 사용하여 간단히 랜덤 포레스트 모델을 구현할 수 있습니다.

### 분류 문제에서의 예시:

```python
python
코드 복사
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score

# 데이터 로드
iris = load_iris()
X, y = iris.data, iris.target

# 데이터셋을 학습과 테스트로 분리
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 랜덤 포레스트 분류 모델 생성
rf = RandomForestClassifier(n_estimators=100, random_state=42)

# 모델 훈련
rf.fit(X_train, y_train)

# 예측
y_pred = rf.predict(X_test)

# 정확도 계산
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")

```

### 회귀 문제에서의 예시:

```python
python
코드 복사
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.datasets import fetch_california_housing
from sklearn.metrics import mean_squared_error

# 데이터 로드
housing = fetch_california_housing()
X, y = housing.data, housing.target

# 데이터셋을 학습과 테스트로 분리
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 랜덤 포레스트 회귀 모델 생성
rf_reg = RandomForestRegressor(n_estimators=100, random_state=42)

# 모델 훈련
rf_reg.fit(X_train, y_train)

# 예측
y_pred = rf_reg.predict(X_test)

# MSE 계산
mse = mean_squared_error(y_test, y_pred)
print(f"MSE: {mse:.2f}")

```

### 6. **랜덤 포레스트의 하이퍼파라미터**

랜덤 포레스트는 여러 하이퍼파라미터를 통해 성능을 조정할 수 있습니다. 주요 하이퍼파라미터는 다음과 같습니다:

- **`n_estimators`**: 학습할 트리의 개수. 일반적으로 트리가 많을수록 성능이 좋아지지만, 너무 많으면 속도가 느려집니다.
- **`max_depth`**: 각 트리의 최대 깊이. 너무 깊으면 과적합이 될 수 있고, 너무 얕으면 성능이 떨어질 수 있습니다.
- **`max_features`**: 각 노드에서 분할할 때 고려할 특징의 개수. 작은 값은 트리 간의 상관성을 줄이는 데 도움을 줍니다.
- **`min_samples_split`**: 노드를 분할하기 위한 최소 샘플 개수. 값을 늘리면 과적합을 방지할 수 있습니다.

### 결론

랜덤 포레스트는 다양한 문제에서 뛰어난 성능을 발휘하는 **강력한 앙상블 학습 방법**입니다. 개별 트리의 단점을 보완하며, 분류 및 회귀 문제에서 매우 유용하게 사용됩니다. 다만, 모델의 해석 가능성이 떨어지고, 대규모 데이터 처리에서는 느릴 수 있다는 단점도 고려해야 합니다.