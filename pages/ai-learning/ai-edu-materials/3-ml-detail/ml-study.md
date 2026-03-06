# 머신러닝 공부

인공지능에서의 퍼셉트론은 생물학적인 뉴런의 구조를 수학적으로 구성한 내용

머신러닝은 단층 퍼셉트론 구조로 되어있음

퍼셉트론의 한 예시는 and, nand, or 게이트등이 있음.

이진 구성에 대한 단순 머신러닝

-이메일의 스펨여부 구분

  1.  스펨 메일과 일반 메일 데이터 확보

1. 메일의 입력 특성(feature) 수동 추출 - word_count, has_free, num_links, sender_score, contains_attachment등을 사람이 설계(각각의 특성을 표현[120, 1, 3, 0.2, 0]
2. 모델 초기화 - 가중치 w와 바이어스 b를 작은 랜덤값 혹은 0으로 설정
3. 순전파(Forward Propagation) - z = sum[i]w[i]x[i] + b | y = sigma(z)[sigmoid 적용 → 0~1 사이값]
4. 손실 계산(Loss Calculation) - 이진 크로스엔트로피 손실 :