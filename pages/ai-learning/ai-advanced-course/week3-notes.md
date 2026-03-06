# 3주 설명내용

4page : 단일 변수(집 크기)를 사용하는 linear gegression 모델

          y = ax + b →  x ⇒ 집 크기, y ⇒ 집 가격

 단일 뉴런 구조

5page : 다중 변수(집 크기, 방 개수, 우편번호, 부의 크기) 

        단일 변수 예측 이후에 여러 특징을 입력 받아 추상적인 특징(가족 크기, 도보 접근성, 학군)을 유추한 뒤 최종 가격(y)를 예측

6page : 입력 특징이 있고 은닉층의 각 뉴런별로 모든 특징이 연결됨(fully connected layer)

              각각의 뉴런은 가중치의 차이를 통해서 특징을 가진 뉴런이됨(ex 크기, 방갯수의 가중치가 큰 뉴런은 가족 크기 뉴런, 우편번호, 부의 크기의 가중치가 큰 뉴런은 학군 뉴런)

기본적인 딥러닝 모델로 mlp(multi-layer perceptron)임

8page : 비정형 데이터 학습에 딥러닝이 강점이 있음

9page : 데이터가 많아질 수록 large nn(neural network) 으로 갈 수록 성능이 증가함

11page : 인공신경망 구조 

       시냅스는 입력 레이어, 시냅스는 weights 인공신경망, 수상돌기(활성화 함수)

퍼셉트론(Perceptron) : 프랑크 로젠블라트(Frank Rosenblatt) 가 제안한 초기 형태의 인공 신경망

Activation

Artivicial Neural Network

Linear Regression : 회귀 함수

Logistic Regression : 이진 분류 Threshold Value 

page12 선형회귀 모델과 로지스틱 회귀 문제가 있음, 로지스틱 회귀는 선형 회귀 모델에 시그모이드 함수를 입혀 0~1까지의 값을 출력하고 threshold value를 기준으로 분류

15page f즉 활성화 함수를 대입하지 않으면 다음 망으로 넘어가도 선형 형태로 나타나게됨

**3. 활성화 함수가 비선형 구조를 만드는 단계적 증명**

활성화 함수가 없을 경우, 신경망은 층을 아무리 깊게 쌓아도 단 하나의 **선형 모델**과 동일해지지만, 활성화 함수가 도입되면 **비선형 구조**가 형성되어 복잡한 패턴 학습이 가능해집니다.

**1단계: 활성화 함수가 없는 신경망의 문제점 (선형성의 유지)**

활성화 함수($f$)가 항등 함수, 즉 **선형 함수**라고 가정해 봅시다. ($f(z) = z$)

![image.png](week4-notes/image.png)

![image.png](week2-notes/Linear%20Regression/image%201.png)

15page

1. Multi-Layered Perceptron(MLP, 다층퍼셉트론)
- **정의:** 여러 개의 층(Layer)으로 구성된 인공 신경망을 의미합니다.
- **다른 명칭:** **피드포워드 신경망 (Feed-forward Neural Network)**이라고도 불립니다. 이는 정보가 **입력층에서 출력층으로 오직 한 방향(순방향)**으로만 전달되기 때문입니다.
- 입력층(Input Layer), 은닉층(Multiple Hidden Layer), 출력층(Output Layer)
1. Feed-forward Neural Network(FNN, 피드포워드 신경망)
- 특징 : 완전 연결(Fully Connected), 비선형성 부여(Sigmoid, Tanh, ReLU)
- 순전파(Forward Propagation) : 입력층에서 출력층까지 순서대로 변수들을 계산하고 저장
- 역전파(Backward Propagation)

        순전파를 통해 얻은 예측값과 정답 간의 오차(Loss)를 계산

        오차를 바탕으로 목적 함수(Loss)에 대한 각 파라미터를의 기울기(Gradient)를 출력츠엥서 입력층 방향으로 역산하여 구하는 과정

         구해진 기울기를 이용해 경사 하강법(Gradient Descent)으로 가중치를 업데이터하며 학습

16page 

새로운 입력 데이터에 대한 최종 예측값(^y)를 내놓은 과정, 즉 추론 과정에 해당합니다.

층이 깊어질 수록 인공 신경망의 표현능력(Representation Power)이 강화

각 뉴런들은 $\mathbf{a_{11}^{(i)[1]} = f \left( \left(W_{11}^{(1)} x_{11}^{(i)} + W_{12}^{(1)} x_{21}^{(i)} + W_{13}^{(1)} x_{31}^{(i)} + \dots \right) + B_{1}^{(1)} \right)}$

17page

층이 깊어질수록 표현능력이 커짐

- **얕은 층 ("Simple"):** 초기 층의 뉴런은 이미지의 **단순하고 국소적인 특징** (예: 수직선, 수평선, 엣지(Edge)와 같은 기본 패턴)을 학습합니다.
- **중간 층:** 중간 층으로 갈수록, 단순 특징들이 조합되어 **중간 수준의 특징** (예: 눈, 코, 입, 귀 등 **객체의 부분**에 해당하는 패턴)을 인식합니다.
- **깊은 층 ("Complex"):** 최종적으로 깊은 층에서는 이 부분적 특징들이 통합되어 **복잡하고 추상적인 특징** (예: **얼굴 전체** 또는 특정 표정, **객체의 고차원적인 개념**)을 파악하게 됩니다.

18page

### A. MSE (Mean Squared Error, 평균 제곱 오차)

- **용도:** 주로 **회귀(Regression)** 문제에 사용됩니다.
- **기능:** 예측값과 실제값의 차이를 **제곱**하여 평균을 낸 값으로, 오차가 클수록 손실에 더 큰 영향을 미칩니다.

### B. Cross-Entropy Loss (CE Loss, 교차 엔트로피 손실)

- **용도:** 주로 **분류(Classification)** 문제에 사용됩니다.
- **기능:** 예측된 확률 분포가 실제 정답 분포와 얼마나 다른지 측정합니다.

19page

![image.png](../../bbp/BBP/meeting-notes/entity-table-guide/image%202.png)

![image.png](week2-notes/Linear%20Regression/image%203.png)

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/reference/image%204.png)

![image.png](../../bbp/BBP/personal-work/lee-kijeong/dev-server-rocky8/Jenkins/config/image%205.png)

![image.png](week3-notes/image%206.png)

![image.png](../../bbp/BBP/personal-work/kim-uiyeon/interview-materials-kimuiyeon/image%207.png)

Gradient Descent

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/reference/image%208.png)

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/reference/image%209.png)

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/reference/image%2010.png)

![image.png](../../bbp/BBP/personal-work/kim-uiyeon/interview-materials-kimuiyeon/image%2011.png)

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/interview-questionnaire/image%2012.png)

| **요소** | **설명** |
| --- | --- |
| **기울기 (Gradient, $\frac{\partial L}{\partial w}$)** | 현재 파라미터($w, b$) 값에서 **손실 함수 $L$이 가장 가파르게 증가하는 방향**과 그 크기를 나타냅니다3. 경사 하강법은 손실을 **최소화**해야 하므로, 이 방향과 **반대**($-$ 부호)로 이동합니다. |
| **학습률 (Learning Rate, $\eta$)** | 파라미터를 업데이트할 때 **얼마나 크게 이동할지**를 결정하는 하이퍼파라미터입니다44. 이 값이 클수록 이동 폭이 커지며, 작을수록 이동 폭이 작아져 **점진적인** 업데이트가 이루어집니다. |
| **반복 (Iteration/Epoch)** | 최적점에 도달할 때까지 이 업데이트 과정을 **수백, 수천, 수만 번 반복**합니다5. 각 반복마다 새로운 기울기가 계산되고 파라미터가 조정되므로, 파라미터는 한 번에 바뀌지 않고 **점진적으로 최적값에 수렴**합니다. |

wnew = wold - 학습률*기울기

21page 결과값은 0에서 1인 분류 문제(개이면 0, 고양이면 1)

실제 값이 0일 경우 -log(1-a)를 사용하여 0일결우 손실률이 0에 1과 가까울 수록 무한대로 진행되도록함, 1일 경우 -loga를 사용하여 1일경우 0 0에 가까울 수록 무한대로 되록록함

이러한 손실함수를 적용한 gradient descent를 적용

24page BGD는 전체 데이터를 한번에 학습하는 방식 → 모든 데이터를 다 한번에 진행해야하므로 컴퓨팅 리소스가 크다.

1000개의 데이터, 입력변수가 1000개 가 있으면 1000개의 입력값들과 출력값을 모두 합쳐서 나타냄

yhat1 = w1*x11 + w2*x21 + w3*x31….+ w1000*x10001 + b1

yhat2 = w1*x12 + w2*x22+w3*x32….+ w1000*x10002 + b2

… yhat1000

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/interview-questionnaire/image%2013.png)

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/reference/image%2014.png)

![image.png](week3-notes/image%2015.png)

모든 w1~w1000까지 미분을 진행함

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/reference/image%2016.png)

[MLP(Multi-Layer Perceptron)](week3-notes/MLP(Multi-Layer%20Perceptron).md)

[Semi-structured Data](week3-notes/Semi-structured%20Data.md)