# 바이오빅데이터플랫폼도메인

소유자: WANSOO KIM
태그: BBP프로젝트진행, 공통개발가이드
최종 편집 일시: 2024년 12월 5일 오후 5:38

# 도메인 구성요소

- 도메인 이름 : IP 주소에 매핑되는 텍스트 문자열(223.130.192.248 → naver.com)

![Untitled](../BBP/personal-work/kim-eunsu/requirements-analysis/Untitled.png)

- nslookup을 통하여 naver.com의 IP 주소 확인 가능
- DNS 서버(도메인과 IP를 매핑해주는 서버) :  192.168.220.245
- 최상위 도메인/1차 도메인(TLD, Top-Level Domain) : 도메인 가장 오르쪽 부분으로 인터넷 주소 체계에서 가장 높은 계층의 도메인(naver.com의 com)
    1. 일반 최상위 도메인(gTLD, generic top-level domain) : 특정 주제나 목적을 나타내는 도메인(com : 영리 목적의 기업이나 단체, net : 네트워크를 관리하는 기관, org : 비영리기관)
    2. **국가 코드 최상위 도메인 (ccTLD, Country Code Top-Level Domain) : 각 나라나 지역을 나타내는 코드로 구성(한국 : kr, 미국 : us)**
- 2차 도메인(SLD, Second-Level Domain) :  naver.com(naver가 sld), korea.ac.kr(ac가 sld)

![Untitled](1-spring-boot-dev/2-servlet/Untitled%201.png)

일반적으로 co.rk, ac.kr을 TLD라고 지칭하기도함

- 루트 도메인(root domain) : 웹 사이트의 최상위 계층
    
    도메인 등록기관에 등록한 이름이 [example.com](http://example.com)이면 루트 도메인
    
- 서브 도메인(Sub domain) : map.naver.com, [mail.naver.com](http://mail.naver.com), www.naver.com 등 루트 도메인 앞에서 용도를 구분해주는 도메인 (www.naver.com의 www는 웹을 의미함)
- 루트도메인 - naver.com, 서브도메인 - www, 1차 도메인 - com, 2차 도메인 - naver

![Untitled](1-spring-boot-dev/2-servlet/Untitled%202.png)