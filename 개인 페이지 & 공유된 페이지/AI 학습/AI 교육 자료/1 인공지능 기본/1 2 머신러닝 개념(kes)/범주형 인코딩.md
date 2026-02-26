# 범주형 인코딩

## ✅ 왜 필요한가?

| 구분 | 예시 | 문제 |
| --- | --- | --- |
| 원본 데이터 | `['red', 'blue', 'green']` | 문자열은 계산 불가 |
| 해결 | → `0`, `1`, `2` or One-hot 등으로 인코딩 | 모델이 이해 가능하게 변환 |

---

## ✅ 대표적인 범주형 인코딩 방법

| 방법 | 설명 | 예시 |
| --- | --- | --- |
| **Label Encoding** | 각 범주를 정수로 매핑 | `'red'→0`, `'blue'→1`, `'green'→2` |
| **One-Hot Encoding** | 각 범주를 이진 벡터로 | `'red'→[1,0,0]`, `'blue'→[0,1,0]` |
| **Ordinal Encoding** | 순서 있는 범주에 정수 부여 | `'low'→0`, `'medium'→1`, `'high'→2` |
| **Binary Encoding** | 정수를 2진수 후 분할 | `'A'→000`, `'B'→001`, `'C'→010` |
| **Target Encoding** | 각 범주의 평균 타겟값 사용 | `'A'→0.45`, `'B'→0.78` (레이블 필요) |
| **Frequency Encoding** | 각 범주의 출현 빈도 사용 | `'A'→100`, `'B'→23` |

---

## ✅ 예시: One-Hot Encoding

입력:

```
less
복사편집
색상: ['red', 'blue', 'green', 'blue']

```

결과:

```
css
복사편집
red   → [1, 0, 0]
blue  → [0, 1, 0]
green → [0, 0, 1]

```

---

## ✅ 방법 선택 기준

| 상황 | 추천 방식 |
| --- | --- |
| 범주 수가 적음 | One-Hot Encoding |
| 순서 있음 | Ordinal Encoding |
| 범주 수가 많음 | Target, Binary Encoding |
| LightGBM/XGBoost 사용 | Label Encoding (내부적으로 처리 가능) |