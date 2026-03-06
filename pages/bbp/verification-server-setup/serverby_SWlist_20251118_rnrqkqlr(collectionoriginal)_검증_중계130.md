# 검증_중계(130)

| 번호 | 영역 | 업무명 | 호스트명 | SW 정보 |  |  |  |  |  |  |  |  |  | 설치 담당 | 구성 담당 | 비고 |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | 구분 | SW명 | 버전 | 계정 | 그룹 | 설치경로 | 로그경로 | 환경파일 | 사용port | 사용port 용도 |  |  |  |  |  |  |  |
| 1 | 검증 | 검증 공통 | btcs001 | 협업SW | Redmine | 5.1.3 | kistibbp | was | /app/redmine | /logs/redmine | /app/redmine/redmine-5.1.3/confing/database.yml /app/redmine/redmine-5.1.3/confing/configuration.yml | tcp_3000 | 웹페이지 접근용도 | 솔리데오 | 솔리데오 | 커뮤니케이션 솔루션 postgresql 설치 및 계정 생성 후 database.yml에서 DB접속 설정 |  |  |  |  |
|  |  |  |  | DBMS | PostgreSQL | 17.6 | postgres | postgres | /app/postgresql | /logs/postgresql | /var/lib/pgsql/17/data/postgresql.conf | tcp_15432 | DBMS 접근 포트 | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | 데브옵스 플랫폼 | GitLab | 17.7.0 | git | git | /app/gitlab |  | /etc/gitlab/gitlab.rb | tcp_8082 | 웹페이지 접근용도 | 솔리데오 | 솔리데오 | 소스코드 형상관리 gitlab 운영에 필요한 모든 구성요소(Ruby, Go, PostgreSQL, Nginx, Redis 등)를 설치해야되서 권장하지 않음 |  |  |  |  |
|  |  |  |  | 아티팩트 저장소 | Nexus | 3.72.0-04 | nexus | was | /app/nexus |  | /app/nexus/etc/nexus.properties | tcp_8081 | 웹페이지 접근용도 lib 다운용도 | 솔리데오 | 솔리데오 | 어플리케이션 라이브러리 관리 현재 개발서버에서 사용 중인 nexus를 백업하여 설치예정 |  |  |  |  |
|  |  |  |  | 자동화 서버 | Jenkins | 2.462.2 | jenkins | jenkins | /app/jenkins |  | /var/lib/jenkins/config.xml | tcp_8080 | 웹페이지 접근용도 | 솔리데오 | 솔리데오 | 소스코드 자동 배포 |  |  |  |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  | - |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | In-Memory DB | Redis | 5.0.3 | redis | redis | /app/redis |  |  | tcp_9105 | api 접근용도 | 솔리데오 | 솔리데오 | 사용자 로그인, 로그아웃 처리 및 세션관리 |  |  |  |  |
|  |  |  |  | WEB | Netty | 4.1.92.Final | kistibbp | was | /app/back-end/gateway | /logs/gateway | - | tcp_9101 | (검증)GateWay 서버 | 솔리데오 | 솔리데오 | 라우팅, 로드밸런싱, 필터링 |  |  |  |  |
|  |  |  |  | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-eureka.jar /app/back-end/bbp-fs.jar /app/back-end/bbp-code.jar | /logs/euraka /logs/file-server /logs/code-server | - | tcp_9102 tcp_9103 tcp_9104 | (검증)Euraka (검증)파일서버 (검증)코드서버 | 솔리데오 | 솔리데오 | 공통 기능 서버 |  |  |  |  |
| 2 | 검증 | 검증 WEB/WAS | btws001 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf | tcp_80 tcp_8081 tcp_8082 tcp_8083 tcp_8084 | (검증)사용자포털 메인 (검증)연구포털 메인 (검증)관리포털 메인 (검증)Smeta 메인 (검증)FrameWrok Docs | 펜타시스템 | 솔리데오 | 사용자,연구,통합관리,Smeta, Framework Docs 포털 Front |  |  |  |  |
|  |  |  |  | WAS | Apache Tomcat | 9.0.97 | tomcat | was | /app/tomcat | /logs/tomcat | /app/tomcat/conf | tcp_8080 | (검증)GIMS 메인 | 펜타시스템 | 인실리코젠 | GIMS |  |  |  |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-user.jar /app/back-end/bbp-research.jar /app/back-end/bbp-manage.jar /app/back-end/bbp-smeta.jar | /logs/user /logs/reserach /logs/manage /logs/smeta | - | tcp_9000 tcp_9010 tcp_9011 tcp_9012 tcp_9013 | (검증)사용자포털 메인 (검증)GIMS 메인 (검증)연구포털 메인 (검증)관리포털 메인 (검증)Smeta 메인 | 솔리데오 | 솔리데오 인실리코젠 | 사용자,연구,통합관리,GIMS,Smeta 포털 Back GIMS는 인실리코젠 작업 및 설치 파일 관련 확인 필요 |  |  |  |  |
|  |  |  |  | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |  |
|  |  |  |  | FTP | sftp |  | root | root |  |  |  |  |  | 펜타시스템 | 인실리코젠 | GIMS 작성 |  |  |  |  |
|  |  |  |  | 도커 | Docker | 28.5.1 | root | root |  |  |  |  |  | 펜타시스템 | 인실리코젠 | GIMS 작성 |  |  |  |  |
|  |  |  |  | 기타 | OpenJDK | 17.0.16 | tomcat | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 인실리코젠 | GIMS 작성 |  |  |  |  |
| 3 | 검증 | 검증 DB | btdb001 | DBMS | PostgreSQL | 17.4 | postgres | postgres | /app/postgresql | /logs/postgresql | /var/lib/pgsql/17/data/postgresql.conf | tcp_15432 |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | DBMS | pgagent | 4.2.3 | postgres | postgres | /app/pgagent | /logs/pgagent | /etc/pgagent/pgagent_17.conf |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/pgagent (schema pgagent 생성필요) |  |  |  |  |
|  |  |  |  | DBMS | pg_hint_plan | 17 | postgres | postgres | postgresql lib파일로 설치됨 |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/extensions (schema extensions 생성필요) |  |  |  |  |
|  |  |  |  | DBMS | pg_jobmon | 1.4.1 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/jobmon (schema jobmon 생성필요) |  |  |  |  |
|  |  |  |  | DBMS | pg_cron | 1.6.7 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/cron (schema cron 생성필요) |  |  |  |  |
|  |  |  |  | DBMS | pg_dbms_job | 1.5.0 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/public |  |  |  |  |
| 4 | 검증 | 검증 유전체브라우저 | btgb001 | WEB/WAS | docker | 28.5.1 | root | root |  |  |  | tcp_8000 | (검증) 유전체브라우저 | 펜타시스템 | 인실리코젠 |  |  |  |  |  |
| 5 | 검증 | 검증 코호트브라우저 | btcb001 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC | 통합검색 전처리 |  |  |  |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  | ~/.condarc |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | SnpEff |  |  |  | /app/conda/env/snpeff |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | SnpSift |  |  |  | /app/conda/env/snpsift |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | Annovar |  |  |  | /app/annovar |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | VEP |  |  |  | /app/conda/env/vep |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | Python | 3.11 |  |  | /app/conda/env/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | bcftools |  |  |  | /app/conda/env/bcftools |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
| 6 | 검증 | 검증 웹분석툴 | btwa001 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |  |
|  |  |  |  | 분석SW | Exomiser | 14.0.0 |  |  | /app/exomiser |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | Galaxy |  |  |  | /app/galaxy | /app/galaxy/database/log/ | /app/galaxy/config/ | tcp_8080 | (검증) galaxy was | 인실리코젠 | 인실리코젠 | 2차년도 구축대상 (변경가능) |  |  |  |  |
|  |  |  |  | 분석SW | toolshed |  |  |  | /app/galaxy/shed_tools | /app/galaxy/database/log/ | /app/galaxy/config/ | tcp_9009 | (검증) galaxy toolshed | 인실리코젠 | 인실리코젠 | 2차년도 구축대상 (변경가능) |  |  |  |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  | ~/.condarc |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | Java | 17 |  |  | /app/conda/env/java |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | 분석SW | python | 3.11 |  |  | /app/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |  |
|  |  |  |  | DBMS | PostgreSQL | 15 | postgre | dba | /app/postgresql | /logs/postgresql | /var/lib/pgsql/data/ |  |  | 펜타시스템 | 인실리코젠 | 2차년도 구축대상 (변경가능) -  galaxy 계정 관리용  - (LDAP 연계 여부에 따라 변경 가능) |  |  |  |  |
| 7 | 검증 | 검증 유전체관리(자료전송) | btgt001 | 기타 | OpenJDK | 17.0.16 | root | root | /app/jdk-17.0.16 |  |  |  |  | 인실리코젠 | 인실리코젠 | GIMS 작성 |  |  |  |  |
|  |  |  |  | FTP | ftp |  | root | root |  |  |  |  |  | 인실리코젠 | 인실리코젠 | GIMS 작성 |  |  |  |  |
| 8 | 검증 | 검증 검색 Master | btsm001 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  | 펜타시스템 | 펜타시스템 | 검색 엔진 |  |  |  |  |
|  |  |  |  |  | Kibana | 8.13.4 | elasticsearch | elasticsearch | /app/kibana | /logs/kibana | /app/kibana/conf/kibana.yml |  |  | 펜타시스템 | 펜타시스템 | 검색 엔진 관리 |  |  |  |  |
| 9 | 검증 | 검증 검색 Worker | btsw001 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  | 펜타시스템 | 펜타시스템 | 검색 엔진 |  |  |  |  |
| 10 | 검증 | 검증 Slurm Master | btlm001 | 인증/디렉터리 | OpenLDAP | 2.4.46 | ldap | ldap | /var/lib/ldap | /var/log/messages | /etc/openldap/slapd.d/ |  |  | 아스카넷 | KOBIC |  |  |  |  |  |
|  |  |  |  | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |  |
| 11 | 검증 | 검증 Slurm Node | btln001 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |  |
|  |  |  |  | 분석SW | python | 3.11 |  |  | /app/conda/env/python |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | java | 17 |  |  | /app/conda/env/java |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | R | 4.4 |  |  | /app/conda/env/r |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | plink |  |  |  | /app/conda/env/plink |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | snpeff |  |  |  | /app/conda/env/snpeff |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | snpsift |  |  |  | /app/conda/env/snpsift |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | vep |  |  |  | /app/conda/env/vep |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | gatk |  |  |  | /app/conda/env/gatk |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | bcftools |  |  |  | /app/conda/env/bcftools |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | vcftools |  |  |  | /app/conda/env/vcftools |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
| 12 | 검증 | 검증 Spark Master | btpm001 | 빅데이터SW | Apache Spark | 3.5.4 | spark | spark | /app/spark | /logs/spark | /app/spark/conf/ |  |  | 펜타시스템 | KISTI | 데이터 처리 |  |  |  |  |
|  |  |  |  | 빅데이터SW | Hail | 0.2.134 | hail | spark | /app/spark/jars | - | - |  |  | 펜타시스템 | KISTI | 유전체 분석 라이브러리 |  |  |  |  |
| 13 | 검증 | 검증 Spark Node | btpn001 | 빅데이터SW | Apache Spark | 3.5.4 | spark | spark | /app/spark | /logs/spark | /app/spark/conf/ |  |  | 펜타시스템 | KISTI | 데이터 처리 |  |  |  |  |
|  |  |  |  | 빅데이터SW | Hail | 0.2.134 | hail | spark | /app/spark/jars | - | - |  |  | 펜타시스템 | KISTI | 유전체 분석 라이브러리 |  |  |  |  |
|  |  |  |  | 분석SW | python | 3.11 |  |  | /app/conda/env/python |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | java | 17 |  |  | /app/conda/env/java |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | R | 4.4 |  |  | /app/conda/env/r |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | plink |  |  |  | /app/conda/env/plink |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | snpeff |  |  |  | /app/conda/env/snpeff |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | snpsift |  |  |  | /app/conda/env/snpsift |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | vep |  |  |  | /app/conda/env/vep |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | gatk |  |  |  | /app/conda/env/gatk |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | bcftools |  |  |  | /app/conda/env/bcftools |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
|  |  |  |  | 분석SW | vcftools |  |  |  | /app/conda/env/vcftools |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |  |
| 14 | 검증 | 검증 연구환경접근 | btam001 | 플랫폼SW | Kubernetes | 1.30.5 |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |  |
| 15 | 검증 | 검증 K8s Master | btcm001 | 플랫폼SW | Kubernetes | 1.30.5 |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |  |
| 16 | 검증 | 검증 K8s Worker | btcw001 | 플랫폼SW | Kubernetes | 1.30.5 |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |  |
| 17 | 중계 | 사용자포털 WAS #1 | buws001 | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-user.jar | /logs/user | - | tcp_9000 |  | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
| 18 | 중계 | 사용자포털 WAS #2 | buws002 | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-user.jar | /logs/user | - | tcp_9000 |  | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
| 19 | 중계 | 파일서버 | bfls001 | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-fs.jar | /logs/file-server | - | tcp_9103 | 파일서버 | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-fm.jar | /logs/file-module | - | tcp_9107 | 파일연동서버 | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
| 20 | 중계 | 파일반출입(SandBox) | bfts001 | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-sd.jar | /logs | - | tcp_9106 |  | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | DBMS | PostgreSQL | 17.4 | postgres | dba | /app/postgresql | /logs/postgresql | /var/lib/pgsql/data/ |  |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
| 21 | 중계 | 포털중계 #1 | bprl001 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf | tcp_80 tcp_8080 tcp_8081 tcp_8082 tcp_8083 tcp_8084 | (검증)사용자포털 메인 (검증)GIMS 메인 (검증)연구포털 메인 (검증)관리포털 메인 (검증)Smeta 메인 (검증)FrameWrok Docs | 펜타시스템 | 솔리데오 | 사용자,연구,통합관리,GIMS,Smeta, Framework Docs 포털 Front |  |  |  |  |
|  |  |  |  | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/euraka.jar /app/back-end/code-server.jar | /logs/euraka /logs/code-server | - | tcp_9102 tcp_9104 | Euraka 코드서버 | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | In-Memory DB | Redis | 5.0.3 | redis | redis | /app/redis | /logs/redis | /etc/redis | tcp_9105 | Redis 서버 | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | WEB | Netty | 4.1.92.Final | kistibbp | was | /app/back-end/bbp-gateway.jar | /logs/gateway | - | tcp_9101 | GateWay 서버 | 솔리데오 | 솔리데오 | 라우팅, 로드밸런싱, 필터링 |  |  |  |  |
| 22 | 중계 | 포털중계 #2 | bprl002 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf | tcp_80 tcp_8080 tcp_8081 tcp_8082 tcp_8083 tcp_8084 | (검증)사용자포털 메인 (검증)GIMS 메인 (검증)연구포털 메인 (검증)관리포털 메인 (검증)Smeta 메인 (검증)FrameWrok Docs | 펜타시스템 | 솔리데오 | 사용자,연구,통합관리,GIMS,Smeta, Framework Docs 포털 Front |  |  |  |  |
|  |  |  |  | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/euraka.jar /app/back-end/code-server.jar | /logs/euraka /logs/code-server | - | tcp_9102 tcp_9104 | Euraka 코드서버 | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | In-Memory DB | Redis | 5.0.3 | redis | redis | /app/redis | /logs/redis | /etc/redis | tcp_9105 | Redis 서버 | 솔리데오 | 솔리데오 |  |  |  |  |  |
|  |  |  |  | WEB | Netty | 4.1.92.Final | kistibbp | was | /app/back-end/bbp-gateway.jar | /logs/gateway | - | tcp_9101 | GateWay 서버 | 솔리데오 | 솔리데오 | 라우팅, 로드밸런싱, 필터링 |  |  |  |  |
| 23 | 중계 | Repo/참조유전체 미러링 | brpm001 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf |  |  | 펜타시스템 | 인실리코젠 |  |  |  |  |  |
| 24 | 중계 | NTP/DNS(중계) | brnd001 | 기타 | Chronyd | 4.5 | root | root | /usr/sbin | /var/log/chrony | /etc/chrony/chrony.conf |  |  | 펜타시스템 | 펜타시스템 | NTP |  |  |  |  |
|  |  |  |  | 기타 | Bind | 9.11.36 | root | root | /usr/sbin | /var/log/named | /etc/named.conf |  |  | 펜타시스템 | 펜타시스템 | DNS |  |  |  |  |
| 25 | 중계 | 참여자연계 | bpcs001 |  | python | 3.11 | root | root | /app/python11 |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |  |
