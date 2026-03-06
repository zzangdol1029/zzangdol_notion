# cmmn-front

소유자: WANSOO KIM
최종 편집 일시: 2025년 9월 10일 오전 11:27

# 공통모듈 과 각 포털 front 연결방법

1. cmmn-front 밑으로 manager-front, user-front, research-front 복사

![image.png](cmmn-front/image.png)

1. cmmn-front package.json에 user-front, research-front, manager-front 추가
    - bbp-cmmn의 변경 사항이 적용되도록 설정
2. 각 포털 qusaur.config.js파일의 eslint 설정 false 설정(디자인만 적용이므로 eslint false)

![image.png](cmmn-front/image%201.png)

# BBP-CMMN nexus 배포

1. package.json의 version 입력 

![image.png](cmmn-front/image%202.png)

1. terminal에서 C:\workspaceReal\cmmn-front\bbp-cmmn 경로 진입하여 신규버전 입력
2. npm login --registry [http://192.168.0.23:8081/repository/npm-private/](http://192.168.0.23:8081/repository/npm-private/) 

로그인 진행

1. 로그인이 안될경우 npm config set registry [http://192.168.0.23:8081/repository/npm-private/](http://192.168.0.23:8081/repository/npm-private/) 로 설정
2. npm publish 로 nexus에 등록
3. 각 포털 package.json 파일에 quasar-app-extension-bbp-cmmn 버전 변경