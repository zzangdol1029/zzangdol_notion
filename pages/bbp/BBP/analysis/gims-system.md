# GIMS 시스템

## **1. 라이브러리 관리**

### **Maven 사용**

- 각 모듈(예: com.insilicogen.gims.archive, com.insilicogen.gims.core 등)과 루트 디렉터리에 pom.xml 파일이 존재합니다.
- 이는 Maven을 사용하여 라이브러리(의존성)와 빌드 관리를 하고 있음을 의미합니다.
- 루트의 pom.xml은 전체 프로젝트의 공통 설정 및 모듈 관리를 담당하고, 각 모듈의 pom.xml은 해당 모듈에 필요한 라이브러리와 빌드 설정을 정의합니다.

### **의존성 관리 방식**

- 공통적으로 사용하는 라이브러리는 루트 pom.xml에 정의하고, 모듈별로 특화된 라이브러리는 각 모듈의 pom.xml에 추가합니다.
- Maven Central, 사내 Nexus 등에서 라이브러리를 자동으로 다운로드하여 관리합니다.

---

## **2. 소스 코드 구성**

### **멀티 모듈 구조**

- 여러 개의 서브 프로젝트(모듈)로 구성되어 있습니다.
- 각 모듈은 독립적으로 빌드될 수 있으며, 필요에 따라 서로 의존성을 가질 수 있습니다.

### **주요 모듈 예시**

- com.insilicogen.gims.archive
- com.insilicogen.gims.core
- com.insilicogen.gims.db
- com.insilicogen.gims.demon
- com.insilicogen.gims.demon.metatrans
- com.insilicogen.gims.demon.proxy
- com.insilicogen.gims.demon.send
- com.insilicogen.filechecker
- com.insilicogen.core

### **각 모듈의 디렉터리 구조**

- src/main/java: Java 소스 코드
- src/main/resources: 설정 파일, 리소스 파일 (예: properties, xml, html, css, js 등)
- src/test/java: 테스트 코드

### **프론트엔드 리소스**

- com.insilicogen.gims.archive/src/main/webapp 하위에 CSS, JS, 이미지, 템플릿 등 웹 리소스가 포함되어 있습니다.
- AngularJS, Bootstrap, jQuery 등 다양한 프론트엔드 라이브러리도 포함되어 있습니다.

### **설정 파일**

- 각 모듈의 resources 폴더에 환경별(dev, prod, local) properties 파일이 존재하여, 환경에 따라 설정을 분리 관리합니다.
- 로그 설정(log4j2.xml), MyBatis 설정 등도 별도 파일로 관리됩니다.

---

## **3. 기타 특징**

- 배치, 데몬, 파일체커 등 다양한 역할의 모듈이 존재하여, 대규모 시스템의 일부로 보입니다.
- README.md, shell/batch 스크립트, settings.xml.template 등 프로젝트 관리 및 배포에 필요한 파일도 포함되어 있습니다.

---

### **요약**

- **라이브러리 관리**: Maven 기반, 각 모듈별 pom.xml로 의존성 관리
- **소스 구성**: 멀티 모듈 구조, 각 모듈은 Java 소스/리소스/테스트/웹 리소스 등으로 세분화
- **환경별 설정**: properties 파일로 환경 분리
- **프론트엔드**: 다양한 JS/CSS 라이브러리 포함

추가로 궁금한 점이나 특정 모듈/파일에 대한 상세 설명이 필요하시면 말씀해 주세요!

font와 back의 구분은 어떤식으로 되어있나요?

현재 프로젝트에서 front-end와 back-end의 구분을 확인해보겠습니다.

Searched

현재 프로젝트에서 **Front-end와 Back-end의 구분**은 다음과 같이 되어 있습니다:

---

## **1. Back-end (서버 사이드)**

### **위치: com.insilicogen.gims.archive/src/main/java/**

- **Java 기반**의 서버 사이드 코드
- **Spring Framework** 사용
- **REST API** 제공

### **주요 구성 요소:**

- **web/**: REST 컨트롤러들 (API 엔드포인트)
- DataQualityController.java
- GenomeAnalysisController.java
- TranscriptomeAnalysisController.java
- ProteomeMetaController.java
- ExcelValidationController.java
- **service/**: 비즈니스 로직 서비스
- **model/**: 데이터 모델 클래스
- **security/**: 인증/인가 관련
- **util/**: 유틸리티 클래스
- **type/**: 타입 정의
- **exception/**: 예외 처리

### **API 엔드포인트:**

- /api/data-quality/** - 데이터 품질 관리
- /api/genome/** - 유전체 분석
- /api/transcriptome/** - 전사체 분석
- /api/excel/** - 엑셀 검증

---

## **2. Front-end (클라이언트 사이드)**

### **위치: com.insilicogen.gims.archive/src/main/webapp/**

- **AngularJS** 기반의 SPA (Single Page Application)
- **JSP** 템플릿 사용
- **Bootstrap** UI 프레임워크

### **주요 구성 요소:**

- **script/**: JavaScript 코드
- controller/ - AngularJS 컨트롤러
- factory/ - API 호출 서비스
- service/ - 공통 서비스
- handler/ - 이벤트 핸들러
- **css/**: 스타일시트
- **images/**: 이미지 리소스
- **templates/**: HTML 템플릿
- **vendors/**: 외부 라이브러리 (AngularJS, Bootstrap, jQuery 등)
- **WEB-INF/views/**: JSP 뷰 파일들

### **주요 JavaScript 파일들:**

- app-login-controller.js - 로그인 처리
- app-main-sidebar-controller.js - 메인 사이드바
- data-quality-*-controller.js - 데이터 품질 관리
- upload-handler.js - 파일 업로드 처리

---

## **3. 아키텍처 패턴**

### **MVC (Model-View-Controller) 패턴:**

- **Model**: Java 서비스/DAO 계층
- **View**: JSP + AngularJS 템플릿
- **Controller**: Spring REST 컨트롤러 + AngularJS 컨트롤러

**계층 구조:textApply to GlobalProper...Front-end (AngularJS + JSP)    ↓ HTTP/REST APIBack-end (Spring Framework)    ↓ Service Layer    ↓ DAO Layer    ↓ Database**

---

## **4. 통신 방식**

### **REST API 통신:**

- Front-end에서 apiService를 통해 Back-end API 호출
- JSON 형태로 데이터 교환
- JWT 토큰 기반 인증 (X-AUTH-TOKEN 헤더)

**예시:javascriptApply to GlobalProper...*// Front-end (AngularJS)*dataQualityFactory.approveNonCancer(idList) {    return apiService.post("/api/data-quality/non-cancer/approve", { idList: idList });}*// Back-end (Spring)*@PostMapping("/api/data-quality/non-cancer/approve")public ResponseEntity<?> approveNonCancer(@RequestBody Map<String, Object> request) {    *// 비즈니스 로직 처리*}**

---

## **5. 특징**

- **하이브리드 구조**: JSP + AngularJS 조합
- **모듈화**: 각 기능별로 독립적인 모듈 구성
- **보안**: Spring Security + JWT 토큰 인증
- **파일 처리**: 멀티파트 업로드 지원
- **데이터 검증**: Front-end + Back-end 이중 검증

이러한 구조로 **Back-end는 API 서버 역할**을 하고, **Front-end는 사용자 인터페이스와 API 호출**을 담당하는 전형적인 웹 애플리케이션 아키텍처를 가지고 있습니다.