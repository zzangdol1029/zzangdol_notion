# 3주차

[lec03__How_to_manange_Dataset_for_student.pptx.pdf](/pages/graduate-school/apprentice-project/week3/lec03__How_to_manange_Dataset_for_student.pptx.pdf)

[lec04__PCA.pptx.pdf](/pages/graduate-school/apprentice-project/week3/lec04__PCA.pptx.pdf)

데이터를 통해서  정보를 추출

nomalization과 standardization 두개의 차이는 stand는 특징을 그대로 가져와서 일반화시킴

DataSet 생성 규칙에서 Shuffling 을 통한 무작위 규칙은 샘플 편향이 발생할 수 있음 그래서

Stratified Sampling 기법을 써서 데이터를 무작위로 섞기 전에, 특정 클래스(또는 범주) 별로 그룹을 나눈 뒤 각 그룹에서 정해진 비율만큼 데이터를 추출

**작동 방식:**

1. **클래스별로 데이터 분리**: 전체 데이터를 `클래스 A`와 `클래스 B`로 나눕니다.
2. **각 클래스에서 비율에 맞게 추출**:
    - `클래스 A` 데이터 900개에서 80%인 720개를 무작위로 선택하여 훈련 세트에 넣습니다. 나머지 180개는 테스트 세트로 보냅니다.
    - `클래스 B` 데이터 100개에서 80%인 80개를 무작위로 선택하여 훈련 세트에 넣습니다. 나머지 20개는 테스트 세트로 보냅니다.

교차 검증은 한정된 데이터에서 training Set에서 validation을 통해서 정확한 하이퍼파라미터를 찾고 이를 통해서 전체 training set을 학습 시킴

- **교차 검증**:
    - **목적**: 여러 하이퍼파라미터 조합 중 가장 성능이 좋은 조합을 찾고, 모델의 성능을 객관적이고 안정적으로 평가하기 위함.
    - **과정**: 전체 데이터를 훈련 데이터와 테스트 데이터로 한 번 나눈 후, 훈련 데이터를 다시 여러 개의 '폴드'로 나누어 반복적으로 훈련과 검증을 수행합니다. 이 과정을 통해 최적의 하이퍼파라미터 값을 결정합니다.
- **최종 모델 학습**:
    - **목적**: 실제 서비스에 배포할 최종 모델의 성능을 극대화하기 위함.
    - **과정**: 교차 검증에서 찾아낸 **최적의 하이퍼파라미터 설정**을 가지고, 처음에 나누었던 **전체 데이터셋(훈련 + 검증용 데이터)**을 사용하여 단 하나의 모델을 처음부터 끝까지 학습시킵니다.

[데이터 전처리](../../bbp/engineering-wiki/data-analysis-basics/data.csv)