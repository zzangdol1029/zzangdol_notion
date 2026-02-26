# 표현학습

### 표현 학습 (Representation Learning)에 대하여

표현 학습(Representation Learning)은 딥러닝에서 중요한 개념 중 하나입니다. 이는 데이터에서 유용한 특징이나 패턴을 자동으로 발견하고, 이를 활용해 원본 데이터를 더 유용한 형태로 변환하는 과정입니다.

이 개념을 이해하기 위해 숫자의 다양한 표현 방식을 예로 들 수 있습니다. 예를 들어, 같은 숫자라도 10진수, 2진수, 또는 로마 숫자(I, II, III 등)로 표현할 수 있습니다. 로마 숫자로 된 복잡한 계산 문제, 예를 들어 'CCCXXXIII ÷ III'와 같은 문제를 풀 때 , 이 숫자를 아라비아 숫자로 변환하면 계산이 훨씬 쉬워집니다. 이처럼, 원시 데이터(로마 숫자)를 더 유용한 표현(아라비아 숫자)으로 변환하는 것이 표현 학습의 핵심입니다.

기존 머신러닝 방식에서는 전문가가 수작업으로 특징을 추출했습니다. 이 방법은 'Human-error'가 발생할 수 있다는 단점이 있었습니다. 반면, 딥러닝에서는 특징 추출(Feature extraction)과 분류(Classification)와 같은 작업을 동시에 학습하여 최적화하는

**End-to-end learning** 방식을 사용합니다.

표현 학습은 크게 두 가지 관점에서 볼 수 있습니다:

1. **지도 학습(Supervised Learning) 관점:** CNN(Convolutional Neural Network)과 같은 모델을 통해 이미지의 픽셀(pixels)에서 엣지(edges), 객체 부분(Object Parts), 그리고 최종적으로 객체(Objects)로 이어지는 계층적인 특징을 단계적으로 추출하는 방식입니다. 이러한 특징 추출은 특정 작업에 의존적(Task dependent)으로 이루어집니다.
2. **비지도 학습(Unsupervised Learning) 관점:** 이 방식은 특정 작업에 독립적(Task independent)으로 특징을 학습합니다. 학습된 특징 표현(Feature Representation)은 이후 다양한 특정 작업(Task)에 활용될 수 있습니다.

표현 학습은 인공지능(Artificial Intelligence), 머신러닝(Machine Learning), 딥러닝(Deep Learning)의 관계에서 딥러닝을 포함하는 더 넓은 개념으로 볼 수 있습니다. 얕은 오토인코더(Shallow Autoencoders)는 표현 학습의 한 예시이고, 다층 퍼셉트론(Multi Layer Perceptrons)은 딥러닝의 한 예시입니다.