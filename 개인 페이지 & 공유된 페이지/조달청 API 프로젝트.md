# 조달청 API 프로젝트

[개발일정](%EC%A1%B0%EB%8B%AC%EC%B2%AD%20API%20%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8/%EA%B0%9C%EB%B0%9C%EC%9D%BC%EC%A0%95.md)

[7월 2주 조사 내용](%EC%A1%B0%EB%8B%AC%EC%B2%AD%20API%20%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8/7%EC%9B%94%202%EC%A3%BC%20%EC%A1%B0%EC%82%AC%20%EB%82%B4%EC%9A%A9.md)

[https://github.com/2wldud98/bid-notification](https://github.com/2wldud98/bid-notification)

[[7월 2주 조사 내용] 메시지 알림, 카카오톡 알림 가격 확인 / 조달청 api 활용 기능 확인](%EC%A1%B0%EB%8B%AC%EC%B2%AD%20API%20%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8/%5B7%EC%9B%94%202%EC%A3%BC%20%EC%A1%B0%EC%82%AC%20%EB%82%B4%EC%9A%A9%5D%20%EB%A9%94%EC%8B%9C%EC%A7%80%20%EC%95%8C%EB%A6%BC,%20%EC%B9%B4%EC%B9%B4%EC%98%A4%ED%86%A1%20%EC%95%8C%EB%A6%BC%20%EA%B0%80%EA%B2%A9%20%ED%99%95%EC%9D%B8%20%EC%A1%B0%EB%8B%AC%EC%B2%AD%20api%20%ED%99%9C%EC%9A%A9%20%EA%B8%B0%EB%8A%A5%20.md)

[7월 3주차 작업내용](%EC%A1%B0%EB%8B%AC%EC%B2%AD%20API%20%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8/7%EC%9B%94%203%EC%A3%BC%EC%B0%A8%20%EC%9E%91%EC%97%85%EB%82%B4%EC%9A%A9.md)

[7월 4주차 작업 내용](%EC%A1%B0%EB%8B%AC%EC%B2%AD%20API%20%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8/7%EC%9B%94%204%EC%A3%BC%EC%B0%A8%20%EC%9E%91%EC%97%85%20%EB%82%B4%EC%9A%A9.md)

조달청 각 기관별 제안 내용 흐름, 제안요청서 목표, 주요기능 요청사항 정리하여 추세및 흐름을 알수 있는 방법 

[추가 개선](%EC%A1%B0%EB%8B%AC%EC%B2%AD%20API%20%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8/%EC%B6%94%EA%B0%80%20%EA%B0%9C%EC%84%A0.md)

[8월 5주](%EC%A1%B0%EB%8B%AC%EC%B2%AD%20API%20%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8/8%EC%9B%94%205%EC%A3%BC.md)

개선 요청 사항

1. 공고조회
조회일자를 1달전 ~ 현재까지로 조회 : 일반적으로는 추후에 올라갈것을 예상하지만 올라왔는지 확인하지 않고 등록 요청을 할수 있음
입찰공고번호와 핸드폰 번호로 중복전송에 대한 validation 생성 : 위와 같이 예외적인 상황을 위해서
사전공고, 낙찰공고도 동일한 조회일자 중복전송 validation 적용 필요
2. 공고조회, 사전공고조회, 낙찰공고조회 모두 비슷한 로직을 쓰는것 같아 보임
우선 각각의 기능들을 구현한 후 겹치는 기능들은 하나의 util로 구현하는 방식으로 개선(ex.문자전송, user_sent 조회 등)
참고 : lms의 범위는 한글 약 1,000자 내외임
3. 공고조회
조회일자를 1달전 ~ 현재까지로 조회 : 일반적으로는 추후에 올라갈것을 예상하지만 올라왔는지 확인하지 않고 등록 요청을 할수 있음
입찰공고번호와 핸드폰 번호로 중복전송에 대한 validation 생성 : 위와 같이 예외적인 상황을 위해서
사전공고, 낙찰공고도 동일한 조회일자 중복전송 validation 적용 필요
4. 공고조회, 사전공고조회, 낙찰공고조회 모두 비슷한 로직을 쓰는것 같아 보임
우선 각각의 기능들을 구현한 후 겹치는 기능들은 하나의 util로 구현하는 방식으로 개선(ex.문자전송, user_sent 조회 등)
lms의 범위는 한글 약 1,000자 내외임
5. 결과 파라미터 추가

 5.1 사전공고 : 의견등록마감일, 접수일시, 배정예산금액

 5.2 공고 : 추정가격