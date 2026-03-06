# 3주차

[패턴인식(3주차).pdf](/pages/graduate-school/pattern-recognition/week3/pattern-recognition-week3.pdf)

page 4 y=f(wx+b) 이고 선형 함수를 f함수(활성화 함수)로 비선형으로 만듬

각 입력값에 weight를 넣어서 이를 뽑아냄

5page

unsupervised learning은 y값이 없는 것이 아니고 labeling이 된것이 아닌것 뿐이다.

8page 데이터 형태, 현재 딥러닝은 비정형 데이터에 대해서 강점을 보이고있음

semi는 반정규화 계층적인 느낌

[정형데이터, 반정형데이터](week3/INDEX.md)

시그모이드 활성화 함수를 쓰는 이유는 그라디언트디센던트를 통해서 미분으로 값을 찾아가기위해 연속적인 값을 가질수 있도록 적용하는 것임(threadhold value)

몇개의 레이어, 각 레이어에 몇개의 뉴런을 할지는 설계로 잡아야함

일반적으로는 레이어는 2~4개, 뉴런은 100~120개정도로 함

page17 결과에 가까운 레이어일 수록 결과값과 유사한 데이터가 있음

학습되지 않은 모델의 weight는 랜덤값

**page(20) Normal Equation**

gradient Descent : 손실값에 대해서 각각의 가중치들이 얼마나 영향도가 있는지를 학인하기 위한 것인 w로 편미분, w1이 손실값에 대한 영향도가 크면 w1을 줄임 영향도의 반대로 줄여나가겠다.

로지스틱 함수는 0또는1이어야만함 왜냐하면 page21의 손실함수는 -가 나올수 없음

데이터 수집 → 전처리 → 모델정의 → 학습방법 정의 → 학습 내용에 대한 fitting

[로지틱스회귀](week3/INDEX.md)