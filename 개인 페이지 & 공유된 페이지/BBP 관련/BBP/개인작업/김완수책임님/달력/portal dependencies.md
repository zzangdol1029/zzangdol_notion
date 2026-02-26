# portal dependencies

날짜: 2025년 3월 6일

dev :api-base, file-module, cert 모듈 사용

api-base > core > base : egovframe

api-base에 설정된 mapper-locations: classpath:mappers/**/*.xml → classpath*:mappers/**/*.xml 로 변경해야 jar파일 xml파일에 대한 경로 확인이 가능하다.