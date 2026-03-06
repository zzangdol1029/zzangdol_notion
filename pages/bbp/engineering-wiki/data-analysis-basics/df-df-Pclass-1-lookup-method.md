# df[df[’Pclass’] ==1] 조회 방식

소유자: WANSOO KIM
최종 편집 일시: 2024년 10월 22일 오후 12:11

Pandas에서 `df[df['Pclass'] == 1]`은 **조건 필터링**을 통해 **DataFrame**에서 특정 조건을 만족하는 행을 선택하는 방식입니다. 이 코드는 `df`라는 **DataFrame**에서 `Pclass` 열의 값이 **1**인 행들만 추출하는 방법입니다. 이 과정을 단계별로 상세하게 설명해보겠습니다.

### 1. `df['Pclass']` — Series 선택

먼저 `df['Pclass']`는 `df`라는 **DataFrame**에서 **'Pclass'**라는 특정 열을 선택하는 것을 의미합니다. 이때 반환되는 결과는 **Series** 객체입니다.

```python
python
코드 복사
pclass_series = df['Pclass']

```

`pclass_series`는 DataFrame에서 'Pclass' 열만 추출한 **Series** 객체입니다. 예를 들어, 데이터가 다음과 같다고 가정해보겠습니다.

```
plaintext
코드 복사
    Name      Pclass   Age
0   John         1      28
1   Anna         3      24
2   Peter        1      35
3   Linda        2      32

```

`df['Pclass']`를 실행하면 다음과 같은 **Series**가 반환됩니다.

```
plaintext
코드 복사
0    1
1    3
2    1
3    2
Name: Pclass, dtype: int64

```

### 2. `df['Pclass'] == 1` — 조건식 평가

이 단계에서는 **불리언 인덱싱(Boolean Indexing)**이 사용됩니다. `df['Pclass'] == 1`이라는 표현식은 'Pclass' 열의 각 값이 **1인지 여부**를 확인하는 조건문입니다. 이 조건은 각 행에 대해 **True** 또는 **False**로 평가됩니다.

```python
python
코드 복사
condition = df['Pclass'] == 1

```

결과는 각 값이 `1`과 같은지 여부에 따라 `True` 또는 `False` 값을 가진 **불리언 Series**로 반환됩니다.

```
plaintext
코드 복사
0     True
1    False
2     True
3    False
Name: Pclass, dtype: bool

```

이 **불리언 Series**는 원래의 `df`와 동일한 인덱스를 가지고 있으며, 각 값이 조건을 만족하는지 여부를 나타냅니다. `True`는 조건을 만족하는 행을 나타내고, `False`는 조건을 만족하지 않는 행을 나타냅니다.

### 3. `df[df['Pclass'] == 1]` — 불리언 인덱싱 적용

마지막으로, `df[df['Pclass'] == 1]`는 **불리언 인덱싱**을 통해 원래의 **DataFrame**에서 `Pclass` 열의 값이 **1**인 행만 필터링합니다.

```python
python
코드 복사
filtered_df = df[df['Pclass'] == 1]

```

불리언 Series의 값이 **True**인 인덱스에 해당하는 행만 선택되어 새로운 **DataFrame**이 반환됩니다. 이 과정은 Pandas가 `True` 값에 해당하는 행만 추출하는 방식으로 작동합니다. 예를 들어:

```
plaintext
코드 복사
    Name      Pclass   Age
0   John         1      28
2   Peter        1      35

```

위 결과는 `Pclass`가 **1**인 행들만 추출된 것입니다.

### 4. 과정 요약

1. `df['Pclass']`는 DataFrame에서 'Pclass' 열을 **Series**로 추출합니다.
2. `df['Pclass'] == 1`은 'Pclass' 열의 값이 1인지 확인하는 **불리언 Series**를 생성합니다.
3. `df[df['Pclass'] == 1]`은 불리언 인덱싱을 사용하여 'Pclass' 열의 값이 1인 행들만 필터링하여 새로운 DataFrame을 반환합니다.

### 5. 코드 실행 순서

Pandas가 이 코드를 처리하는 순서는 다음과 같습니다:

1. **열 선택**: `df['Pclass']`를 통해 'Pclass'라는 열을 **Series**로 선택.
2. **조건 평가**: `== 1`을 사용하여 각 값이 1과 같은지 비교하여 **불리언 Series**를 생성.
3. **행 필터링**: **불리언 인덱싱**을 사용하여 원래 DataFrame에서 **True**인 행들만 선택.

이 방식은 데이터프레임에서 특정 조건을 만족하는 데이터만 필터링할 때 매우 유용하며, 다양한 조건을 결합하여 복잡한 필터링 작업도 쉽게 수행할 수 있습니다.

### 추가 예시: 다중 조건 필터링

불리언 인덱싱을 사용하여 다중 조건을 적용할 수도 있습니다. 예를 들어, `Pclass`가 1이고, `Age`가 30 이상인 경우만 필터링하려면:

```python
python
코드 복사
filtered_df = df[(df['Pclass'] == 1) & (df['Age'] >= 30)]

```

- **`&` 연산자**는 **AND** 조건을 적용하며, 두 조건을 모두 만족하는 행만 반환합니다.