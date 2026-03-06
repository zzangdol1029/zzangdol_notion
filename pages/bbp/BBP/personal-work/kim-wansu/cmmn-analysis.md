# Cmmn 분석

## 1. **`api-base` 모듈**

### 주요 파일:

- `CmmnDetailCodeService.java`: 비즈니스 로직이 구현되어 있는 서비스 계층.
- `CmmnDetailCodeRepositorySupport.java`: 데이터 액세스 계층 지원 인터페이스.
- `CmmnDetailCodeRepositorySupportImpl.java`: 위 인터페이스의 구현체로, 데이터 조회 비즈니스 로직 또는 복잡한 쿼리 처리를 담당.

### 예상 역할:

- **핵심 기능**: `api-base` 모듈은 프로젝트의 API 제공 역할을 담당합니다.
    - 서비스 계층 (`Service`)가 비즈니스 로직.
    - 리포지토리 (`Repository`)를 통해 데이터베이스 연결.
- **상호 작용**:
    - 다른 모듈에서 공통적으로 필요한 데이터나 로직이 이곳에서 제공될 가능성이 높습니다.
    - `CmmnDetailCodeRepositorySupportImpl`은 데이터베이스와 직접 연결되어 복잡한 검색 및 조회 작업을 처리.

---

## 2. **`dev` 모듈**

### 주요 파일:

- `application.yml`: 개발 환경 설정 (ex: 로컬 IP, 포트 번호, DB 이름 등의 개발에 특화된 환경).
- `build.gradle`: 개발 모듈 전용 Gradle 스크립트.

### 예상 역할:

- **핵심 기능**: 이 모듈은 프로젝트의 개발 환경에서 실행할 기본 설정을 제공합니다.
    - `dev` 모듈의 설정으로 인해, 여러 환경 (운영/테스트)과 분리된 설정 관리를 지원합니다.

---

## 3. **`file-server` 모듈**

### 주요 파일:

- `Application.java`: Spring Boot 애플리케이션 진입점.

### 예상 역할:

- **핵심 기능**: 파일 저장 및 관리 (ex: 파일 업로드/다운로드, 스트리밍).
- **상호 작용**:
    - `api-base` 또는 다른 서비스들로부터 요청을 받아 디스크 또는 클라우드 스토리지와 상호작용.

---

## 4. **`code` 모듈**

### 주요 파일:

- `application.yml`: 코드 관련 설정 파일 (다른 서비스와 공유할 가능성 높음).
- `build.gradle`.

### 예상 역할:

- **핵심 기능**: 공통 코드(CmmnCode) 관리.
    - 예를 들어, 프로젝트에서 공통적으로 사용되는 데이터 모델 또는 enum 유형 정의.
- **상호 작용**:
    - `api-base` 및 기타 모듈에 의해 참조될 가능성이 큽니다.
    - 프로젝트 전체에서 재사용 가능한 코드 관리 (공통 비즈니스 로직, 엔티티, 상수 등).

---

## 5. **`jwt` 모듈**

### 예상 역할:

- **핵심 기능**: 인증 및 권한 부여 처리.
    - JWT (JSON Web Token)를 생성하고 검증하는 역할.
- **상호 작용**:
    - `api-base` 또는 `gateway` 같은 모듈과 강하게 연결됩니다.
    - 사용자 로그인/권한 검증 시 사용됩니다.

---

## 6. **`base` 모듈**

### 예상 역할:

- **기반 구조 제공**:
    - 유틸리티 (Utility classes) 및 공통 라이브러리를 모아 둔 모듈.
- **상호 작용**:
    - 프로젝트의 모든 모듈에서 참조되는 필수적인 기능 제공.

---

## 7. **`core` 모듈**

### 예상 역할:

- **핵심 도메인 기능**과 프로젝트 전반에 사용되는 주요 로직을 캡슐화.
    - 프로젝트의 주요 데이터 모델과 비즈니스 로직이 위치할 확률이 큼.
- **상호 작용**:
    - 모든 상위 계층 모듈들이 의존할 가능성.
    - `api-base`와 강한 연계가 예상됩니다.

---

## 8. **`cert` 모듈**

### 예상 역할:

- 인증 및 SSL/TLS 관련 처리.
    - 사용자 인증서, 암호화 키 관리 등.
- **상호 작용**:
    - `jwt` 또는 `gateway`와 상호작용하여 보안을 강화합니다.

---

## 9. **`gateway` 모듈**

### 예상 역할:

- 프로젝트의 **API Gateway**.
    - 사용자 요청을 적절한 모듈 (`api-base`, `file-server`)로 라우팅하고 인증, 로깅 처리.
- **상호 작용**:
    - 모든 주요 서브 모듈과 연결되며, 사용자 인터페이스와 모듈 간의 진입점 역할.
    - `jwt` 또는 `cert` 모듈과 통합하여 보안을 강화.

---

## 모듈 간 상호작용 요약

1. **`gateway`**: 모든 사용자 요청은 Gateway를 통해 들어옴.
2. **`jwt`/`cert`**: 요청 인증 및 보안 처리.
3. **`api-base`**: 주 비즈니스 로직을 처리하며, 필요 시 다른 모듈 (`code`, `file-server`) 호출.
4. **`code`**: 공통 코드, 데이터, 설정 참조 제공.
5. **`file-server`**: 파일 데이터 관리.
6. **`base/core`**: 유틸리티 및 핵심 도메인 기능 제공.
7. **`dev`**: 개발 환경 설정.
    
    [JWT 설명](cmmn-analysis/jwt-explanation.md)
    

[gradle 설명](cmmn-analysis/gradle-guide.md)

back-end/bbp-fs.jar : 파일서버
back-end/bbp-code.jar : 코드서버
back-end/bbp-eureka.jar : 유레카서버
back-end/bbp-gateway.jar : 게이트웨이서버
back-end/bbp-smeta.jar : 메타관리시스템
back-end/bbp-cert.jar : 인증서버
back-end/bbp-portal.jar : 포털서버