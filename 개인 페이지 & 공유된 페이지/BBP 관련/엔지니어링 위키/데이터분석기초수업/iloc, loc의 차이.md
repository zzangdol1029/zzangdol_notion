# iloc, loc의 차이

소유자: WANSOO KIM
최종 편집 일시: 2025년 9월 19일 오후 4:04

df.iloc(1:5, 2:4)일 때는 정수 형태로 slice함

1이상 5미만, 2이상 4미만으로 1~4까지의 인덱스. 2~3까지의 열번호를 slice함

df.loc(1:5, “Survived”:”Name”)일 때는 value 형태로 slice함

1,2,3,4,5를 가지는 인덱스, Survived, Pclass, Name이라는 열로 나타남