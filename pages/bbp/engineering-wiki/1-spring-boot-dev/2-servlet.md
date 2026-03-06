# 2. 서블릿

소유자: WANSOO KIM
최종 편집 일시: 2024년 8월 9일 오후 5:53

# 2.1 서블릿 시작하기

JVM 기반에서 웹 갭ㄹ하기 위한 명세서이자 API

서블릿을 실행하려면 웹 애플리케이션 컨테이너가 필요함

Java EE(Enterprise Edition)에 포함된 스펙 주으이 하나로 자바에서 HTTP 요청과 응답을 처리하기 위한 내용을 담고 있음

![Untitled](../../BBP/personal-work/kim-eunsu/requirements-analysis/Untitled.png)

## 2.1.1 서블릿 설정

Gradle을 이용해 서블릿을 이용한 개발환경 설정

Gradle : Maven, Ant 와 같은 빌드 도구(Javav에서 라이브러리를 편리하게 추가할 수 있는 도구)

# 2.2 서블릿 내부 동작

## 2.2.1 서브릿 생명 주기

웹 애플리케이션 컨테이너에서 콘텍스트가 초기화되면 생명주기가 시작됨

1. 초기화(initialize) : 로드한 서블릿의 인스턴스를 생성하고 리소스를 로딩
2. 서비스(service) : 클라이언트의 요청에 따라 호출할 메서드를 결정
3. 소멸(destroy) : 서블릿 언로드(런타임 오류, 서블릿 컨테이너 종료)

![Untitled](2-servlet/Untitled%201.png)

### 2.2.1.1 서블릿 초기화와 init 메서드

init 메서드는 초기화를 담당하는 역할을 수행하는 메서드

일반적으로 서블릿을 만들 때에는 HttpServlet(추상 클래스)을 상속받아서 만듬

URL 매핑은 WebServlet 어노테이션(annotation)으로 작성

- 서블릿 3.0 이후 버전 부터 xml 없이 서블릿과 url을 매핑할 수 있

# 2.3 서블릿 활용

## 2.3.1 HTTP 요청과 응답

### 2.3.1.1 GET 요청 처리

서블릿에서는 doGet 메서드를 이용해 GET 메서드 방식의  요청을 응답받을 수 있음

doGet은 HttpServletRequest(요청 정보)와 HttpServletResponse(브라우저에 정보를 표현)를 파라미터로 전달받도록 되어있음

![Untitled](2-servlet/Untitled%202.png)

### 2.3.1.2 POST 요청 처리

서블릿의  doPost 메서드는 post 요청에 대해서만 처리한 method임

### 2.3.1.3 HTML 폼 데이터 전송

Post 방식은 주로 폼(form)에서 데이터를 입력 후 전송할 때 사용하는 회원가입, 로그인 등의 기능을 구현할 때 쓰임

![Untitled](1-dev-env-evolution/Untitled%203.png)

![Untitled](1-dev-env-evolution/Untitled%204.png)

## 2.3.2 멀티파트

바이너리 데이터 전송을 위해 사용

서블릿 3.0 이후부터는 서블릿 스펙이 multipart가 추가되어 별도의 라이브러리 없이 구현 가능

![Untitled](../bbp-glossary/Untitled%205.png)