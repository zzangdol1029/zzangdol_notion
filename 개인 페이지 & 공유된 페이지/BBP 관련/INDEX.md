# BBP 관련 문서 허브

**바이오빅데이터플랫폼(BBP)** 프로젝트와 관련된 모든 문서를 모아둔 공간입니다.

---

## 구성 개요

| 영역 | 설명 | 문서 수 |
|------|------|---------|
| [**BBP 프로젝트**](BBP/) | 회의록, 분석, 프로젝트 작업, 개인작업 등 프로젝트 핵심 문서 | ~400개 |
| [**검증서버 설치**](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/) | 검증 환경 구축 (DB, GitLab, Jenkins, Nexus, Redis 등) | ~30개 |
| [**SOL-Meta 포팅 작업**](SOL-Meta%20%ED%8F%AC%ED%8C%85%20%EC%9E%91%EC%97%85/) | SOL-Meta 시스템의 새 환경 포팅 (Ubuntu, PostgreSQL, Docker) | ~7개 |
| [**엔지니어링 위키**](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/) | 기술 문서 (Spring Boot, JPA, 데이터 분석, 공통모듈 등) | ~50개 |

---

## 1. BBP 프로젝트

바이오빅데이터플랫폼 구축 프로젝트의 전체 문서입니다.

### 1-1. 프로젝트 주요 문서

- [의정원 관련 전체 WBS 사전 회의](BBP/%EC%9D%98%EC%A0%95%EC%9B%90%20%EA%B4%80%EB%A0%A8%20%EC%A0%84%EC%B2%B4%20WBS%20%EC%82%AC%EC%A0%84%20%ED%9A%8C%EC%9D%98%202e6e5fc43e2080c1bf3fd0de25f8e461.md) — 의정원 장비 도입 일정, 데이터 개방 범위 논의
- [의정원 통합 WBS 협의](BBP/%EC%9D%98%EC%A0%95%EC%9B%90%20%ED%86%B5%ED%95%A9%20WBS%20%ED%98%91%EC%9D%98%202e7e5fc43e2080abacfaf450fa3e57be.md) — 연구신청 절차, 심의 프로세스, tier1 통계 지표 정의
- [바이오빅데이터 플랫폼 구축 2차 워크숍](BBP/%EB%B0%94%EC%9D%B4%EC%98%A4%EB%B9%85%EB%8D%B0%EC%9D%B4%ED%84%B0%20%ED%94%8C%EB%9E%AB%ED%8F%BC%20%EA%B5%AC%EC%B6%95%202%EC%B0%A8%20%EC%9B%8C%ED%81%AC%EC%88%8D%202d8e5fc43e208089ad23dcbb7d966cee.md) — 바이오 정보 법률 추진, 개인정보 위험성 대비

### 1-2. 회의록 (195건)

프로젝트 진행 과정의 주간보고, 기술 회의, 면담 등을 기록합니다.

**주간보고 시리즈** — 2주차 ~ 80주차까지의 주간보고 및 리뷰  
**기술 회의** — 개발서버 구축, K8S, VDI, VPN, 네트워크 보안, 코호트 빌더  
**면담/협의** — 의정원 연계, 분양신청, 참여자관리시스템, 외부기관 면담  
**기타** — 디자인 시연, UI 설계, 엔티티 테이블 작성 가이드, 품질교육

> 전체 회의록은 `BBP/회의록/` 폴더를 참조하세요.

### 1-3. 분석

- [GIMS 시스템](BBP/%EB%B6%84%EC%84%9D/GIMS%20%EC%8B%9C%EC%8A%A4%ED%85%9C%20225e5fc43e2080399dcadd8cc2c4fa40.md) — Maven 기반 모듈 구조 분석
- [요구사항 이해](BBP/%EB%B6%84%EC%84%9D/%EC%9A%94%EA%B5%AC%EC%82%AC%ED%95%AD%EC%9D%B4%ED%95%B4%20d44217ffa46944719a1c97d617c11f6e.md) — 면담계획서, 면담질의서, 용어집
- [요구사항 정의](BBP/%EB%B6%84%EC%84%9D/%EC%9A%94%EA%B5%AC%EC%82%AC%ED%95%AD%EC%A0%95%EC%9D%98%20112e5fc43e2080bea1a3f537f24f02b5.md)

### 1-4. 프로젝트와 작업

**프로젝트 단계:**
개념설계 → 시스템개발전략수립 → 요구사항 이해/정의 → 공통모듈구축 → 단계말평가

**주요 작업물:**
요구사항정의서 · 요구사항명세서 · 면담계획서 · 면담결과서 · 용어집  
데이터사전 · 데이터도메인정의서 · 데이터모형기술서  
개발표준 정의 · 공통테이블설계 · 디자인기획  
MSA 게이트웨이 · 포털별 프로젝트 구성 · 세션관리 · 테스트전략 수립

### 1-5. 개인작업

| 담당자 | 주요 내용 |
|--------|----------|
| **김완수 책임** | Cmmn 분석, Cmmn-front 분석, 일일 작업 기록 |
| **김은수 책임** | 캘린더 작업, PostgreSQL 설정, 참여자관리시스템 발표 |
| **이기정 책임** | 개발서버 구축(Rocky Linux 8) — GitLab, Jenkins, Nexus, Nginx, Postgres |
| **김의연 담당** | 면담질의 자료, 사용자 정리, 요구사항 분석 |
| **이지영 담당** | 회의 정리, 면담, 분양신청 프로세스, 참여자관리시스템 |
| **홍성하 책임** | 개인 작업 기록 |

---

## 2. 검증서버 설치

검증 환경에 필요한 서버 인프라를 구축하는 과정의 문서입니다.

### 서버 접속 및 계정

- [서버 접속 정보](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/%EC%84%9C%EB%B2%84%20%EC%A0%91%EC%86%8D%202a9e5fc43e2080a68648c1bd6ee08f9c.md) — IP, 계정, 디렉토리 구조
- [WEB 계정 정보](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/WEB%20%EA%B3%84%EC%A0%95%20%EC%A0%95%EB%B3%B4%202b6e5fc43e208047b803ca2d0d349027.md) — Nexus, Jenkins, GitLab, Redis 계정
- [계정정책](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/%EA%B3%84%EC%A0%95%EC%A0%95%EC%B1%85%202aee5fc43e20808d9e0ae4a84d5b96d3.md) — GitLab/Jenkins 역할별 권한 정책

### 설치 가이드

| 구성요소 | 설명 |
|----------|------|
| [Java 설치](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/java%20%EC%84%A4%EC%B9%98%202a3e5fc43e2080699da0cd193b6134bc.md) | OpenJDK 17 오프라인 설치 |
| [GitLab 설치](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/GitLab%20%EC%84%A4%EC%B9%98%202a1e5fc43e2080649489f9b814e69015.md) | 오프라인 GitLab CE 설치 및 계정 일괄 등록 |
| [Jenkins 설치](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/jenkins%20%EC%84%A4%EC%B9%98%202a3e5fc43e2080268a08f48d8b9bf0f3.md) | 오프라인 Jenkins RPM 설치, systemd 서비스 설정 |
| [Nexus 설치](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/nexus%20%EC%84%A4%EC%B9%98%202a1e5fc43e2080cf9d9af63d65adaadb.md) | Nexus 이관 및 실행 |
| [Nginx 설정](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/nginx%20%EC%84%A4%EC%A0%95%202b2e5fc43e208008b1acc10390657e85.md) | nginx 기본 설정 |
| [Redis 설치](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/redis%20%EC%84%A4%EC%B9%98%202a3e5fc43e2080a891decc770e53db16.md) | 오프라인 설치, 포트/계정/방화벽 설정 |
| [Redmine 설치](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/redmine%20%EC%84%A4%EC%B9%98%202a3e5fc43e2080b0a0d6c9ebf35124b4.md) | 의존성 패키지 설치 순서 |
| [PostgreSQL (Redmine 전용)](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/Postgresql%20%EC%84%A4%EC%B9%98%28redmine%20%EC%A0%84%EC%9A%A9%29%202a1e5fc43e2080f2adf3fb5514d0bbb7.md) | PostgreSQL 17 설치 및 redmine DB 생성 |
| [V3 설치](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/V3%20%EC%84%A4%EC%B9%98%202f6e5fc43e2080a18cbad4f145b73ec5.md) | V3 Net for Linux 오프라인 설치 |

### DB 이관

- [DB이관 개요](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/DB%EC%9D%B4%EA%B4%80%202a9e5fc43e2080cea5ebc0359faa6ac7.md)
- PostgreSQL 초기 설정 — postgresql.conf, 롤/권한, 스키마, 테이블스페이스, Extension
- DB 현행화 작업 — dump, rename, import, 테이블스페이스 지정
- Dump 파일 생성, pgAgent 설정/포트 설정

### 운영

- [시스템 재기동](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/%EC%8B%9C%EC%8A%A4%ED%85%9C%20%EC%9E%AC%EA%B8%B0%EB%8F%99%202c5e5fc43e2080f9bde4ce79099e4517.md) — nexus, redmine, jenkins, redis, gitlab, postgresql, pgagent
- [소스코드 설정](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/%EC%86%8C%EC%8A%A4%EC%BD%94%EB%93%9C%20%EC%84%A4%EC%A0%95%202b6e5fc43e20805c91bdd533ddfe67a3.md) — Nexus 경로, Front/Back 버전, 파일서버 스토리지
- [프로젝트 18일 전 준비 작업](%EA%B2%80%EC%A6%9D%EC%84%9C%EB%B2%84%20%EC%84%A4%EC%B9%98/%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8%2018%EC%9D%BC%20%EC%A0%84%20%EC%A4%80%EB%B9%84%20%EC%9E%91%EC%97%85%202ade5fc43e20807da130cbc5a55ea14f.md) — 검증 환경 체크리스트

---

## 3. SOL-Meta 포팅 작업

SOL-Meta 시스템을 새 환경으로 이관하는 작업 문서입니다.

| 단계 | 문서 |
|------|------|
| **1. OS 설치** | [Ubuntu OS 설치](SOL-Meta%20%ED%8F%AC%ED%8C%85%20%EC%9E%91%EC%97%85/Ubuntu%20OS%20%EC%84%A4%EC%B9%98%2029ae5fc43e20805e98f5ec4a55750b70.md) — Ubuntu 이미지, IP 설정, SSH, 방화벽 |
| **2. 네트워크** | [네트워크 설정작업](SOL-Meta%20%ED%8F%AC%ED%8C%85%20%EC%9E%91%EC%97%85/%EB%84%A4%ED%8A%B8%EC%9B%8C%ED%81%AC%20%EC%84%A4%EC%A0%95%EC%9E%91%EC%97%85%2029ae5fc43e20802da541f12ce7100db8.md) — SSH 접속 설정, Nginx 설치 |
| **3. DB 설치** | [PostgreSQL 설치 및 데이터 이관](SOL-Meta%20%ED%8F%AC%ED%8C%85%20%EC%9E%91%EC%97%85/Postgresql%20%EC%84%A4%EC%B9%98%20%EB%B0%8F%20%EB%8D%B0%EC%9D%B4%ED%84%B0%20%EC%9D%B4%EA%B4%80%2029ae5fc43e20806f8d23fc4e7f82c645.md) — PostgreSQL 17 설치, 인코딩, DB/계정 생성, 데이터 이관 |
| **4. Docker** | [Docker 이미지 생성](SOL-Meta%20%ED%8F%AC%ED%8C%85%20%EC%9E%91%EC%97%85/Sol-meta%20front%2C%20back%20Docker%20%EC%9D%B4%EB%AF%B8%EC%A7%80%20%EC%83%9D%EC%84%B1%2029ae5fc43e208008aa99ee5ea3f6f169.md) — Front/Back Docker 이미지 생성 |

---

## 4. 엔지니어링 위키

프로젝트 기술 문서와 학습 자료를 정리한 위키입니다.

### 프로젝트 기본

- [BBP 용어정리](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/BBP%20%EC%9A%A9%EC%96%B4%EC%A0%95%EB%A6%AC%20a45f7d3cb7e340df9a411e2390489a5e.md) — 안심활용센터, 심화분석센터, 코호트, Tier 등
- [바이오빅데이터플랫폼 도메인](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/%EB%B0%94%EC%9D%B4%EC%98%A4%EB%B9%85%EB%8D%B0%EC%9D%B4%ED%84%B0%ED%94%8C%EB%9E%AB%ED%8F%BC%EB%8F%84%EB%A9%94%EC%9D%B8%204d932c54fb4b4dde8ca1196e66c9335e.md) — TLD, SLD, 서브도메인 구성
- [프로젝트 진행 순서](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8%20%EC%A7%84%ED%96%89%20%EC%88%9C%EC%84%9C%20030b59ae961a40bba8b3dc6d261034a7.md) — 착수보고회 → WBS → 요구사항 → 개발
- [BBP01 NAS 서버 접속](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/BBP01%20NAS%20%EC%84%9C%EB%B2%84%20%EC%A0%91%EC%86%8D%2010be5fc43e2080f5be92f1dd1cc0fb67.md)

### 기술 학습

| 주제 | 설명 |
|------|------|
| [1. Spring Boot 개발](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/1%20Spring%20Boot%20%EA%B0%9C%EB%B0%9C%20e454634bcd494321864b0118adce9d4c.md) | 개발환경 변화, 서블릿 |
| [2. JPA 학습](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/2%20JPA%20%ED%95%99%EC%8A%B5%20197e0c4d7b16409a8729ee8ebbe6e2c2.md) | JPA 관련 |
| [3. 엘라스틱 서치](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/3%20%EC%97%98%EB%9D%BC%EC%8A%A4%ED%8B%B1%20%EC%84%9C%EC%B9%98%208e86a466df9d4d368c0a1f29be3c9b83.md) | ElasticSearch |
| [5. 네트워크 설정](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/5%20%EB%84%A4%ED%8A%B8%EC%9B%8C%ED%81%AC%20%EC%84%A4%EC%A0%95%201c2e5fc43e208035b233def5bed390cf.md) | iptime 등 |

### 공통모듈 & 프로젝트 설정

- [공통모듈 정리](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/%EA%B3%B5%ED%86%B5%EB%AA%A8%EB%93%88%EC%A0%95%EB%A6%AC%201c9e5fc43e2080998087f1934320a136.md) — cmmn-front 연결, Nexus 배포, file-server, ElasticSearch/FluentBit, Code Generator
- [프로젝트 설정](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8%20%EC%84%A4%EC%A0%95%201c8e5fc43e2080f2b984e90d8c8b1348.md) — Front 설정(IntelliJ Vue, npm), GIT 권한

### 데이터 분석 기초 수업

머신러닝/딥러닝 기초 학습 자료입니다.

- Pandas — Series, DataFrame, iloc, loc
- 회귀분석 · RandomForest · Overfitting/Underfitting
- 이상치(Outlier, BoxPlot) · 다중공선성
- 선형대수학을 통한 딥러닝 · 가중치 활용

### AI 교육 준비

- [AI 교육 준비일정](%EC%97%94%EC%A7%80%EB%8B%88%EC%96%B4%EB%A7%81%20%EC%9C%84%ED%82%A4/AI%20%EA%B5%90%EC%9C%A1%20%EC%A4%80%EB%B9%84%EC%9D%BC%EC%A0%95%20225e5fc43e20809db589d1c7608801aa.md)
- AI의 정의/주요분류/활용범위 · 머신러닝 개념 · 딥러닝 개념 · GPT 개념

---

> 각 섹션의 상세 문서는 해당 폴더 내의 .md 파일을 직접 참조하세요.
