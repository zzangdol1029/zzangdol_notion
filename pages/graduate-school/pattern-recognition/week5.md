# 5주차

[패턴인식(5주차).pdf](/pages/graduate-school/pattern-recognition/week5/pattern-recognition-week5.pdf)

4주차 복습

Binary Classification 은 0아니면1로 출력이 1개임(sigmoid funciton 적용 0아니면 1이므로)

multi-Class Classification은 여러개의 값이 나옴(동물 예측등 여러개의 출력이 나옴) 여러개의 출력 중 하나만 1이되도록 label을 설정해야함

multi-label Classification은 

sigmoid function을 사용하면 미분값 기울기가 0.25이하로 되어서 반복해서 곱하면 매우 작은 값(0)으로 수렴하게 됨

과적합(overfitting) : 학습데이터의 다양성이 부족(양이 많은 것이 아닌 다양한 유형의 데이터), 데이터의 양이 정해져있으면 모델의 복잡도가 클 수록 overfitting이 커질 가능성이 커짐

class imbalance