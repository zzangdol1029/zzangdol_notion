# 2차

### 퍼셉트론(Perceptron)

퍼셉트론은 신경망과 딥러닝의 가장 기본적인 구성 요소로, **입력 값**과 **가중치**를 곱한 값들의 합이 특정 임계값(Threshold)을 넘는지 여부에 따라 **출력 값**을 결정하는 인공 신경 모델입니다.

입력(x)     가중치(w)

x₁  ----→ w₁ ----┐
│
x₂  ----→ w₂ ----┤
│          활성화 함수
x₃  ----→ w₃ ----┼───[Σ]───→ f(Σwx + b) ───→ 출력(y)
│
⋮                │
│
xₙ  ----→ wₙ ----┘

(Σwx + b 값이 활성화 함수를 통과하여 최종 출력을 결정)

![image.png](../../ai-learning/ai-advanced-course/week4-notes/image.png)

### 퍼셉트론 학습 과정

퍼셉트론은 오차(error)를 이용해 가중치(w)와 편향(b)을 반복적으로 수정합니다.

1. 초기값 설정: 가중치 w와 편향 b를 임의로 설정
2. 입력 데이터를 퍼셉트론에 전달하여 출력값 yyy 획득
3. 실제값(target)과 출력값(y)의 차이를 계산하여 오차를 구함
4. 오차에 따라 가중치를 수정하여, 오차를 줄임
5. 원하는 오차 범위 내에 들어올 때까지 2~4 단계를 반복

이 과정을 통해 데이터를 정확히 분류할 수 있는 최적의 가중치를 찾습니다.

### 퍼셉트론의 한계와 다층 퍼셉트론

단일 퍼셉트론은 **선형적으로 분리 가능한(linearly separable)** 문제만 해결 가능합니다.

예를 들어, **XOR 문제**처럼 선형 분리 불가능한 문제는 해결할 수 없습니다.

이를 극복하기 위해 **다층 퍼셉트론(MLP, Multi-layer Perceptron)**을 사용합니다. 이는 퍼셉트론을 여러 층으로 쌓아, 복잡한 비선형 문제를 해결합니다.

입력층              은닉층               출력층
x₁ ----→ ○\                   / ○ ----→ y₁
○ ---→ ○ ---→ ○
x₂ ----→ ○/                   \ ○ ----→ y₂

AND, NAND, OR 게이트는 퍼셉트론으로 구현이 가능하지만 비선형적인 XOR 게이트는 퍼셉트론으로 구현이 불가능함

![image.png](../../ai-learning/ai-advanced-course/week2-notes/Linear%20Regression/image%201.png)

![image.png](../../bbp/BBP/meeting-notes/entity-table-guide/image%202.png)

![image.png](../../ai-learning/ai-advanced-course/week2-notes/Linear%20Regression/image%203.png)

![image.png](../../bbp/BBP/personal-work/lee-jiyoung/notes/reference/image%204.png)

# Numpy 버전 퍼셉트론 (AND, OR, NAND, XOR)

```python
import numpy as np

def step_function(x):
    return np.where(x >= 0, 1, 0)

def perceptron(x, w, b):
    x = np.array(x)
    w = np.array(w)
    return step_function(np.dot(x, w) + b)

def AND(x1, x2):
    w = [1, 1]
    b = -1.5
    return perceptron([x1, x2], w, b)

def OR(x1, x2):
    w = [1, 1]
    b = -0.5
    return perceptron([x1, x2], w, b)

def NAND(x1, x2):
    w = [-1, -1]
    b = 1.5
    return perceptron([x1, x2], w, b)

def XOR(x1, x2):
    s1 = NAND(x1, x2)
    s2 = OR(x1, x2)
    return AND(s1, s2)

# 테스트
if __name__ == "__main__":
    gate_functions = {'AND': AND, 'OR': OR, 'NAND': NAND, 'XOR': XOR}

    for gate_name, gate_func in gate_functions.items():
        print(f"\n{gate_name} 게이트 결과")
        for x1 in [0, 1]:
            for x2 in [0, 1]:
                print(f"{x1} {gate_name} {x2} = {gate_func(x1, x2)}")

```