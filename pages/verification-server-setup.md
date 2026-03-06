# 검증서버 설치

[검증영역 포털 접속 정보](/pages/bbp/verification-server-setup/verificationareaportalaccessinfo.md)

[시스템 재기동](/pages/bbp/verification-server-setup/system-restart.md) (재기동 절차 요약)

[서비스별 서버 종료/기동 가이드](/pages/bbp/verification-server-setup/server-shutdown-guide.md) (Jenkins, GitLab, Redis, Nexus, Redmine, Tomcat, Nginx)

[nexus 설치](/pages/bbp/verification-server-setup/nexus-install.md)

[Postgresql 설치(redmine 전용)](/pages/bbp/verification-server-setup/postgresql-install(redmine-dedicated).md)

[GitLab 설치](/pages/bbp/verification-server-setup/gitlab-install.md)

[jenkins 설치](/pages/bbp/verification-server-setup/jenkins-install.md)

[redmine 설치](/pages/bbp/verification-server-setup/redmine-install.md)

[java 설치](/pages/bbp/verification-server-setup/java-install.md)

[redis 설치](/pages/bbp/verification-server-setup/redis-install.md)

[서버별 SW목록](/pages/bbp/verification-server-setup/serverby-SWlist-index.md) (시트별 문서 9개)

[검증서버 설정정보 (시트1)](/pages/bbp/verification-server-setup/verificationserverconfiginfo_Sheet1.md) · [시트2](/pages/bbp/verification-server-setup/verificationserverconfiginfo_Sheet2.md)

설치 테스트 서버정보

ip : 192.168.0.75

port : 22

ssh -p 22 test@192.168.0.75

pwd : test12#$

root / Cloud12#$

jekins / jenkins12#$

redis / redis12#$

[DB이관](/pages/bbp/verification-server-setup/db-migration.md)

[PostgreSQL 17 & pgBackRest 운영 가이드](/pages/bbp/verification-server-setup/postgresql-pgbackrest-guide.md) (백업·복구, PITR)

[서버 접속](/pages/bbp/verification-server-setup/server-access.md)

[프로젝트 18일 전 준비 작업](/pages/bbp/verification-server-setup/project-18day-pre-prep-work.md)

[계정정책](/pages/bbp/verification-server-setup/accountpolicy.md)

nginx 점검, web/was 서버점검, gitlab 프로젝트 등록 및 사용자 점검, jenkins 점

[nginx 설정](/pages/bbp/verification-server-setup/nginx-config.md)

1. nexus 삭제 후 신규 설치
2. 공통모듈 jenkins ci/cd 설
3. gitlab 각 로컬 소스코드 다운로드
4. userfront, user 소스에서 검증 영역 nexus 보고 설정
5. userfront → [bbp01.iptime.org](http://bbp01.iptime.org) 를 보도록하여 front, back 소스 검증 DB는 검증영역 DB로
6. 추후 ci/cd 설정 후 공통 모듈 올라가면 검증영역을 바라도록하여 진행

[소스코드 설정](/pages/bbp/verification-server-setup/source-code-config.md)

[WEB 계정 정보](/pages/bbp/verification-server-setup/WEB-account-info.md)

[시스템 재기동](/pages/bbp/verification-server-setup/system-restart.md)

https://dlp.solideos.co.kr:8443/system/config/policyIndex.do

bio_admin

a12345!@

v3서버 설치

[V3 설치](/pages/bbp/verification-server-setup/v3-install.md)

[본관 2층 검증 접속 PC](/pages/bbp/verification-server-setup/main-bldg-2floor-verification-access-PC.md)
