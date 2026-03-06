# 데이터분석기초수업

소유자: WANSOO KIM
최종 편집 일시: 2025년 10월 14일 오후 4:18

colab작업소스

[Titanic_데이터분석.ipynb](data-analysis-basics/Titanic_%25EB%258D%25B0%25EC%259D%25B4%25ED%2584%25B0%25EB%25B6%2584%25EC%2584%259D.ipynb)

[train.csv](data-analysis-basics/train.csv)

기상청 및 다른 titanic데이터

[data.csv](data-analysis-basics/data.csv)

[data2.csv](data-analysis-basics/data2.csv)

[test.csv](data-analysis-basics/test.csv)

[gender_submission.csv](data-analysis-basics/gender_submission.csv)

colab → python 관련된 기능을 실행할 수 있는 사이트

kaggle → 데이터 분석을 위한 자료를 받아올 수 있는 사이트

titanic → 데이터 분석 기초 데이터

train.csv → 데이터를 기초로 생존 확률을 분석하기 위한 테스트 데이터

pandas는 Python에서 데이터 분석을 위한 강력한 라이브러리입니다. 주요 기능은 다음과 같습니다:

- 데이터 프레임 생성 및 조작: 2차원 테이블 형태의 데이터를 쉽게 다룰 수 있습니다.
- 데이터 정제: 결측치 처리, 중복 제거 등 데이터 클리닝 작업을 수행할 수 있습니다.
- 데이터 병합: 여러 데이터셋을 조인하거나 연결할 수 있습니다.
- 그룹화 및 집계: 데이터를 그룹화하고 다양한 통계 함수를 적용할 수 있습니다.
- 시계열 데이터 처리: 날짜와 시간 데이터를 효과적으로 다룰 수 있습니다.
- 데이터 시각화: matplotlib과 연동하여 데이터를 시각화할 수 있습니다.

pandas는 대용량 데이터를 효율적으로 처리할 수 있어 데이터 과학 분야에서 널리 사용됩니다.

pandas로 데이터를 import하고 info() 함수를 통해서 가져온 데이터에 대해서 분석을 진행한다.

colab에 분석할 csv 파일을 올리고 해당 파일의 경로 입력을 통하여 데이터 프레임 생성 후 출력

밑의 Titanic CSV 파일을 가지고 테스트 진행

[train.csv](data-analysis-basics/train%201.csv)

```
# pandas 라이브러리를 pd로 임포트 (데이터 분석에 사용할 라이브러리)
import pandas as pd

# CSV 파일을 읽어서 데이터프레임으로 변환하여 df에 저장 (파일 경로는 '/content/train.csv')
df = pd.read_csv("/content/train.csv")

# 데이터프레임의 상위 5개 행을 출력하기 전에 구분선 출력
print("df.head----------------------------------------------------------------------")

# 데이터프레임의 상위 5개 행을 출력 (데이터의 구조를 미리 확인)
print(df.head())

# 'Pclass' 열의 평균값을 출력하기 전에 구분선 출력
print("df.Pclass.mean()----------------------------------------------------------------------")

# 'Pclass' 열의 평균값을 계산하고 출력 (승객 등급에 대한 평균 값 확인)
print(df["Pclass"].mean())

# 데이터프레임의 전체 정보를 출력하기 전에 구분선 출력
print("df.info()----------------------------------------------------------------------")

# 데이터프레임의 정보 출력 (각 열의 데이터 타입, 비어 있는 값(결측값) 여부를 확인)
print(df.info())

# 데이터프레임의 기초 통계량을 출력하기 전에 구분선 출력
print('df.describe()---------------------------------------------------------')

# 수치형 데이터에 대한 기초 통계량(평균, 표준편차, 최소/최대값 등)을 요약하여 출력
print(df.describe())

# 데이터프레임에서 결측값 개수를 출력하기 전에 구분선 출력
print('df.isnull.sum---------------------------------------------------------')

# 각 열의 결측값 개수를 출력 (결측값이 있는지 확인)
print(df.isnull().sum())

# 마지막 구분선 출력 (분석 결과를 시각적으로 구분하기 위함)
print('---------------------------------------------------------')
```

선형회귀는 일반적인 데이터 분석에 활용됨

 독립 변수(피처)와 종속 변수(타겟) 사이의 선형 관계

비선형회귀는 독립 변수와 종속 변수 사이의 관계가 선형이 아닐 때 사용

딥러닝을 통해서 확인을함

- 독립 변수와 종속 변수의 관계가 선형적이지 않을 때, 단순한 선형 모델로는 관계를 설명할 수 없습니다.
- 이럴 때는 비선형 회귀를 사용하여 곡선이나 복잡한 함수를 통해 데이터의 복잡한 관계를 모델링해야 합니다.

- **인구 성장 모델**: 초기에는 천천히 증가하다가 어느 시점 이후 기하급수적으로 증가하는 패턴을 보일 수 있습니다. 이때, 선형 회귀는 적합하지 않고, 비선형적인 모델이 필요합니다.
- **바이러스 확산**: 바이러스 전파 속도는 시간이 지남에 따라 처음에는 느리다가, 어느 순간부터 급격히 증가하고, 다시 감소하는 양상을 보일 수 있습니다. 이런 경우에도 비선형 모델을 사용해야 합니다.
- **광고비와 매출**: 광고비를 처음 소폭 증가시킬 때 매출은 크게 늘어나지만, 어느 한도를 넘어서면 더 이상 매출에 큰 영향을 미치지 않는 포화 현상이 발생할 수 있습니다. 이 관계 역시 선형이 아닌 비선형적입니다.

기상청 데이터로 테스트 실행

[data2.csv](data-analysis-basics/data2%201.csv)

```
import pandas as pd  # pandas 라이브러리를 pd라는 이름으로 임포트

# euc-kr 인코딩으로 CSV 파일 읽기
pddata = pd.read_csv("/content/data2.csv", encoding='euc-kr')

# 구분선 출력
print('----------------------------------------------------------------------------------------')

# 읽어온 데이터의 상위 5개 행을 출력하여 데이터 확인
print(pddata.head())

# 열 이름 중 '\t\t지점번호'라는 열을 '지점번호'로 변경 (replace 대신 rename 사용)
pddata = pddata.rename(columns={'\t\t지점번호': '지점번호'})  # 열 이름에서 탭을 제거하고 지점번호로 변경

# 구분선 출력
print('----------------------------------------------------------------------------------------')

# 데이터프레임 내 모든 탭('\t') 문자를 빈 문자열('')로 대체 (replace 사용, 정규표현식 적용)
pdata = pddata.replace('\t', '', regex=True)

# 탭 문자가 제거된 후 상위 5개 행 출력
print(pdata.head())

```

`import csv`와 `import pandas`는 둘 다 **CSV 파일을 처리**하는 데 사용되지만, 각각의 용도와 효용성에 차이가 있습니다. 어떤 상황에서 어떤 라이브러리를 사용할지 결정하는 데 도움을 줄 수 있는 비교를 통해 각각의 차이를 알아보겠습니다.

### 1. **`csv` 모듈**

`csv` 모듈은 **Python 표준 라이브러리**로, 기본적인 CSV 파일 읽기 및 쓰기 기능을 제공합니다. 주로 **단순한 CSV 파일**을 처리할 때 사용됩니다.

### 장점:

- **경량**: `csv` 모듈은 Python 표준 라이브러리로, 별도의 설치가 필요 없으며, 가벼운 CSV 파일 처리가 가능합니다.
- **기본적인 CSV 처리 기능 제공**: 간단한 CSV 파일을 읽고, 데이터를 순차적으로 처리하거나 출력할 수 있습니다.
- **메모리 효율적**: 큰 파일을 처리할 때 메모리 사용량을 줄일 수 있는 방법을 제공합니다. 예를 들어, 한 번에 한 줄씩 읽어오는 방식으로 메모리를 절약할 수 있습니다.

### 단점:

- **복잡한 작업 처리 부족**: CSV 파일에서 필터링, 정렬, 그룹화 등의 복잡한 데이터 분석 작업을 하기엔 기능이 제한적입니다.
- **매뉴얼한 작업 필요**: 데이터를 다룰 때 수동으로 반복 작업을 해야 하며, 여러 행과 열을 처리하는 데 있어 반복적인 코드 작성이 필요합니다.

### 2. **`pandas` 라이브러리**

`pandas`는 데이터 분석과 조작을 위한 강력한 라이브러리로, CSV 파일뿐만 아니라 **다양한 형태의 데이터**를 다룰 수 있습니다. 데이터 프레임이라는 고급 자료 구조를 사용하여 데이터를 더 편리하고 효율적으로 처리할 수 있습니다.

### 장점:

- **고급 데이터 분석 기능**: 필터링, 그룹화, 집계, 결측치 처리 등 복잡한 작업을 간단하게 수행할 수 있습니다.
- **편리한 데이터 조작**: 데이터 프레임을 사용해 열 단위의 작업이나 다차원 배열 처리가 매우 쉽습니다.
- **다양한 파일 포맷 지원**: CSV 파일뿐만 아니라 Excel, SQL, JSON 등 여러 형식의 데이터를 다룰 수 있습니다.
- **효율적인 데이터 처리**: 큰 데이터셋을 처리할 때도 상대적으로 빠르고 직관적입니다.
- **시각화와 연동**: `pandas`는 다른 라이브러리와 쉽게 통합되어 데이터 시각화나 더 고급 분석을 진행할 수 있습니다.

### 단점:

- **메모리 사용량**: `pandas`는 메모리 내에서 모든 데이터를 처리하므로, 매우 큰 데이터셋을 처리할 때 메모리 부족 문제가 발생할 수 있습니다.
- **설치 필요**: `pandas`는 표준 라이브러리가 아니므로, 사용하기 전에 별도의 설치가 필요합니다 (`pip install pandas`).

### 결론

- **`csv` 모듈**은 간단한 CSV 파일 작업에 적합하며, 추가 라이브러리 없이 가볍고 효율적으로 사용 가능합니다. 파일이 작고, 기본적인 읽기/쓰기 작업만 필요하다면 이 모듈이 충분합니다.
- **`pandas` 라이브러리**는 고급 데이터 분석 및 처리 기능을 제공하며, 복잡한 데이터셋을 다루는 데 유용합니다. 필터링, 정렬, 통계 처리 등이 필요한 경우 `pandas`를 사용하는 것이 훨씬 더 간편하고 강력한 방법입니다.

```
import csv
import chardet

# euc-kr 인코딩을 사용하여 CSV 파일을 열고 파일 객체를 생성
f = open("/content/data.csv", encoding='euc-kr')

# CSV 파일을 읽기 위해 csv.reader를 사용하여 데이터를 처리
data = csv.reader(f)

# 데이터를 저장할 리스트 생성
data_list = []

# CSV 파일의 모든 행을 읽어와 data_list에 추가
for row in data:
    data_list.append(row)

# 모든 데이터를 출력
print(data_list)

# 전체 데이터의 행 개수 출력
print(len(data_list))

# 12번째 행부터 3968번째 행까지 슬라이싱하여 data_list에 저장
data_list = data_list[12:3968]

# 빈 값을 가진 행을 제외한 새 리스트를 생성
cleaned_data = [row for row in data_list if row]

# 슬라이싱된 데이터 리스트의 첫 번째 행과 마지막 행 출력
print('--------------------data_list slice-------------')
print(data_list[0])  # 첫 번째 행
print(data_list[-1])  # 마지막 행

# 슬라이싱된 데이터 리스트 전체 출력
print(data_list)

# 빈 값을 제외한 데이터 리스트 출력
print(cleaned_data)

# 빈 값을 제외한 데이터 리스트의 첫 번째 행과 마지막 행 출력
print(cleaned_data[0])  # 첫 번째 행
print(cleaned_data[-1])  # 마지막 행

# 특정 열(5번째 열)의 최대값을 찾기 위해 초기값 설정
hdata = -3.5

# 슬라이싱된 데이터 리스트에서 각 행을 순회
for row in data_list:
    # 행의 길이가 5 이상이고, 5번째 열(인덱스 4)이 빈 값이 아닌 경우
    if len(row) >= 5 and row[4] != '':
        # 5번째 열의 값을 float로 변환하여 dhdata에 저장
        dhdata = float(row[4])
        # dhdata가 현재 최대값(hdata)보다 크면 hdata를 dhdata로 업데이트
        if dhdata > hdata:
            hdata = dhdata

# 5번째 열에서 발견한 최대값을 출력
print(hdata)
```

Pandas를 이용하여 데이터 분석에 활용이 가장 많음

Titanic 데이터

Survived : 0 사망, 1 생존

# 분석할 데이터의 형태를 확인

Pandas의 df.head(), df.info(), df.describe() 함수를 통하여 가져온 데이터의 형태를 인식

df.head()는 1~5까지의 데이터 출력함

df.info()는 데이터 레코드 개수와 각 데이터별 빈값에 대한 정보, type등을 확인한다.

df.describe()를 통하여 확인 분석할 데이터 중 숫자형 데이터에 대한 통계적인 정보

분포도

# 데이터 분석에 대한 중요한 처리

- 결측치에 대한 확인
- 문자열에 encoding 처리
    
    (데이터에 대한 학습을 통해서 딥러닝, 머신러닝 학습이 진행됨, 성별이라고하면 각 문자열에 대한 숫자 처리를 통하여 기준치에 대한 학습을 진행할 수 있도록 해야함.)
    
- 이상치(튀는값, outlier)에 대한 처리

# Pandas를 통한 데이터 분석

pandas는 dataframe가 series 2개의 데이터 구조를 통하여 진행함

[DataFrame](data-analysis-basics/DataFrame.md)

[Series](data-analysis-basics/Series.md)

DataFrame을 통한 데이터 분석을 진행함

2차원 데이터는 dataFrame

1차원 데이터는 Series

temp = df[”Pclass”] == 1

해당 dataFrame의 Pclass값들을 가져와서 1과 같은 값들을 temp Series에 담는다.

temp의 데이터 타입은 Series

Series 요소 데이터의 type은 boolean

df[temp] → 해당 데이터 프레임 값 중 series 요소 데이터가 true인 data를 출력함 ⇒ 동일 df[df[”Pclass”] == 1]

1. 원하는 데이터를 필터링함

# * 참고

[Outlier(이상치)](data-analysis-basics/Outlier(outlier).md).md)

[결측치](data-analysis-basics/BoxPlot.md)

[RandomForest](data-analysis-basics/RandomForest.md)

[회귀분석](../BBP/analysis.md)

[데이터학습에서의 가중치 활용](data-analysis-basics/BoxPlot.md)

[선형대수학을 통한 딥러닝](../../graduate-school/deep-learning.md)

[Pandas iloc](data-analysis-basics/Pandas%20iloc.md)

[인터프리터](data-analysis-basics/BoxPlot.md)

[다중공선성](data-analysis-basics/BoxPlot.md)

Another Day

1. 데이터 Sorting
2. 데이터 전처리(빠진 데이터 채움, 이상한 데이터 처리, 문자열 데이터을 인코딩을 통해서 학습이 가능한 숫자형 데이터로 처리
3. 인공지능학습

### EDA 및 데이터 분석 프로세스 요약

1. **문제 정의**: 분석 목표를 명확히 설정.
2. **데이터 수집**: 문제 해결을 위한 데이터 수집.
3. **데이터 이해 및 탐색 (EDA)**: 데이터의 기본 분포, 이상치, 결측치 확인 및 데이터 시각화.
4. **데이터 전처리**: 결측치 처리, 이상치 제거, 데이터 형식 변환 등.

      - 비선형구조를 가지고 있는 여러개의 영향을 가진 데이터를 조합하여 선형으로 표현될 수 있는 데이터를 생성하여 dataframe열에 추가한다.(키, 체중의 조합을 통한 BMI 데이터를 만들고 이를 비만지수에 영항이 들어가는것을 확인한다.)

1. **데이터 분석 및 모델링**: 통계 분석 또는 머신러닝을 통한 예측 모델링.
2. **결과 해석 및 시각화**: 분석 결과를 시각화하고 해석하여 인사이트 도출.
3. **결론 도출 및 보고**: 분석 결과를 정리하고, 문제 해결책을 제안.

다중공상성

판다스, 사이킷런, 텐서플로우… 

LLM 허밍스 학습, OPENAI

판다스를 통한 모데리링은 사이킷런

EDA → 데이터

[Series와 열의 차이](data-analysis-basics/Series-and-column-diff.md)

[df[df[’Pclass’] ==1] 조회 방식](%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%B6%84%EC%84%9D%EA%B8%B0%EC%B4%88%EC%88%98%EC%97%85/df%5Bdf%5B%E2%80%99Pclass%E2%80%99%5D%20==1%5D%20%EC%A1%B0%ED%9A%8C%20%EB%B0%A9%EC%8B%9D.md)

[iloc, loc의 차이](data-analysis-basics/iloc-loc-diff.md)

[BoxPlot](data-analysis-basics/BoxPlot.md)

[Overfitting, Underfitting](data-analysis-basics/Overfitting,%20Underfitting.md)

# 머신러닝

비지도학습 : 정답값을 가지고 있지 않은 학습방법

지도학습 : 정답값을 가지고 있는 학습방법

정답값을 맞추는 확률을 높이기 위해서 각 영향을 주는 변수들에 대한 가중치를 조절함

테스트 데이터 → 학습을 통해 생성된 모델을 가지고 정답을 맞춰보는 데이터(학습과정에 영향이 없는 데이터)

트레이닝 데이터 → 생존을 맞추기 위한 모델을 만들기 위한 학습 데이터

randomForest는 생성한 모델의 기능에 대해서 비교를 하기 위한 모델로 많이 쓰임

randomForest의 정확도와 비교를 하여서 더 낳은 모델이라고 표현할 수 있음

다양한 모델링 기법을 통해서 모델을 생성한 뒤에 하이퍼파라미터 수정을 진행하여 가장 좋은 머신러닝 모델을 생성함

randomforest 

n_estimators : 결정을하는 트리의 갯수

min_samples_leaf : 최소 노드의 leaf 갯수

머신러닝과 딥러닝의 차이는 레이어의 차이