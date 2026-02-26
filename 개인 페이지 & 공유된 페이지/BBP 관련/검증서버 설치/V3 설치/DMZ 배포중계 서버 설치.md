# DMZ 배포중계 서버 설치

# [매뉴얼] V3 Net for Linux Server 설치 및 오프라인 업데이트 가이드

> **작성일:** 2026-02-12
> 
> 
> **대상 프로젝트:** KISTI 바이오 빅데이터 플랫폼 (DMZ 배포중계 서버)
> 
> **담당자:** 솔리데오 김완수 책임
> 

---

## 1. 사전 준비 (Preparation)

설치에 필요한 계정 정보 및 필수 파일을 미리 확보합니다.

### 🔐 접속 정보

- **다운로드 사이트:** [안랩 내정보 관리](https://www.ahnlab.com/kr/site.main.do)
- **로그인 계정:** `webmaster@solideos.com` / `solideos#001`
- **오프라인 인증 주소:** [AhnLab Offline Auth](https://mycompany.ahnlab.com/license/offlineAuth)

### 📦 필수 파일 목록

| **구분** | **파일명** | **경로 (웹사이트 내)** |
| --- | --- | --- |
| **설치 파일** | `v3net-linux-3.6.23.5.1420.tar` | 설치파일 탭 |
| **엔진 파일** | `onetouch_unix.tar` | 엔진파일 탭 (Linux/Unix 서버용) |
| **리포팅 툴** | `ahnrpt-linux.tar` | - |
| **추가 패치** | `v3update.sh` | 콜센터 별도 수신 파일 |

---

## 2. 기존 버전 제거 (Uninstall)

기존에 설치된 버전이 있는 경우 다음 명령어로 제거를 진행합니다.

Bash

`cd /usr/local/v3net/
./uninstall.sh`

---

## 3. 프로그램 설치 (Installation)

### 3.1 파일 업로드 및 압축 해제

1. 배포중계 서버의 `/tmp` 폴더로 설치 파일을 복사합니다.
2. 아래 명령어를 순차적으로 실행합니다.

Bash

`# 1차 압축 해제
uncompress v3net-linux-3.6.23.5.1420.tar

# 최종 압축 해제
tar xvf v3net-linux-3.6.23.5.1420.tar

# 설치 디렉터리 이동
cd /tmp/v3net`

### 3.2 설치 스크립트 실행

`./install.sh` 실행 후 아래 정보를 입력합니다. (대부분 기본값 활용)

| **항목** | **입력 값** | **비고** |
| --- | --- | --- |
| **계약 동의** | `y` | 소프트웨어 사용권 및 ASD 참여 동의 |
| **설치 경로** | `/usr/local/v3net` | 기본 디렉터리 사용 |
| **Company** | `kisti` |  |
| **Department** | `bio` |  |
| **UserName** | `admin` |  |
| **Language** | `1` | Korean |
| **Auto start** | `No` | 수동 시작 설정 |
| **Product No** | `4R24-C9M6-69R0-DWMD-399D` |  |
| **AhnLab Manager** | `N` | 연동 안 함 |

---

## 4. 제품 활성화 및 인증 (Activation)

### 4.1 오프라인 인증 파일 생성

Bash

`# 서비스 시작
cd /usr/local/v3net
./v3net.sh start

# CLI 실행 및 인증 파일 추출
cd /usr/local/v3net/bin
./v3netcli
> action offline export`

- 생성된 `/tmp/auth.oafq` 파일을 USB 등으로 복사하여 외부망(인터넷 가능 PC)으로 이동합니다.

### 4.2 오프라인 인증 진행

1. [안랩 오프라인 인증 페이지](https://mycompany.ahnlab.com/license/offlineAuth) 접속
2. `auth.oafq` 업로드 후 인증 진행 → `auth.oafp` 파일 다운로드
3. 다운로드한 `auth.oafp` 파일을 서버의 `/tmp` 폴더에 업로드합니다.

### 4.3 라이선스 적용

Bash

`cd /usr/local/v3net/bin
./v3cli
> action offline import`

---

## 5. 엔진 업데이트 및 웹 콘솔 설정

### 5.1 웹 콘솔 활성화

외부에서 웹으로 접속할 수 있도록 포트를 개방합니다.

Bash

`./v3cli
> settings general set webuse 1 webport 8081 webdataport 50052
> settings general show  # 설정값 확인`

### 5.2 엔진 패치 (Offline Update)

1. `/tmp/engine` 폴더에 `onetouch_unix.tar` 업로드 및 압축 해제

Bash

`gunzip onetouch_unix.tar
tar -xvf onetouch_unix.tar`

1. 업데이트 경로 지정 및 실행

Bash

`./v3cli
> settings update set serverset 1 localurl /tmp/engine
> action update start`

---

## 6. 주의사항 및 트러블슈팅 (Troubleshooting)

> 💡 **Caddy 서버 관련**
> 
> 
> `./v3net.sh status` 확인 시 `caddy` 상태가 **Running**이 아니면 웹페이지 접근이 불가능합니다. 현재 환경에서는 caddy가 지속적으로 활성화되지 않는 이슈가 확인되었습니다.
> 
- **추가 패치 진행:** 콜센터를 통해 수신한 `v3update.sh` 파일을 실행하여 패치를 완료하십시오.
- **미해결 시:** 추가 패치 후에도 정상 작동하지 않을 경우 안랩 콜센터에 재문의가 필요합니다.

---

## 7. 추가 패치 진행

- [v3update.sh](http://v3update.sh) 파일을 통해 추가 패치 진행 → /usr/local/v3net/에 파일 위치
- 패치 후 ./v3net.sh stop/start를 통해 재기동
- ./v3net.sh status에서는 모든 프로세스가 정상적으로 동작함을 확인
- 웹 화면이 나오지 않아 ./v3cli 진입 후 settings webport 88 로 포트번호 변경
- ipv6 disable로 설정
- firefox 보안 관련 기능 모두 종료
- [https://127.0.0.1:88](https://127.0.0.1:88) 로 접속 시 정상 접속확인(kistibbp / Cloud12#$%)

---

**Last Updated:** 2026. 02. 12.

**안랩ASK** (ASK)

2026년 2월 11일 17:28 GMT+9

안녕하십니까? AhnLab 기술지원센터 백수훈입니다. 

제품 실행에 필요한 파일이 없어 문제가 발생한 것으로 확인됩니다. 

 [솔리데오](https://ahnlab0.sharepoint.com/:f:/s/ext_ask/IgAQMYAhX89IR6HBd8kcVvNSAWOU8NcmtLEZNDdYmjuOJqA?e=f813sZ) 위 링크를 통해 파일을 다운로드 받아주시기 바랍니다.  

먼저 v3update.sh 파일을 V3 가 설치된 서버로 이동하여 실행을 해주시기 바랍니다.(./v3update.sh)  

만약에 그래도 안된다면 patchset.zip 파일로 작업이 필요하니 해당 파일을 다운로드 받아주시고 

서버실에 가셔서 위의 v3update.sh 먼저 해보시고 안되면 전화를 부탁드리겠습니다  

감사합니다 .

---