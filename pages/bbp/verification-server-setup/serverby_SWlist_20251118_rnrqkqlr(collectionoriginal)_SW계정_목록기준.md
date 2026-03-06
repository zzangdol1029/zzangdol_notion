# ##SW계정_목록(기준)##

| ◈ BBP UID/GID 생성 기준 ◈ |  |  |  |  |  |  | ◈◈   계정 생성 규칙(준수 필!!!)   ◈◈ |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 구분 | UID 범위 | 그룹 |  | 비고 |  |  | ● UID는 끝자리(일 단위)가 1~9까지 1씩 증가 생성 |  |  |  |  |  |  |  |
|  |  | Group | GID |  |  |  | ● GID는 끝에서 두자리(십 단위)가 10씩 증가 생성, 0번은 통합그룹명에 할당(ex. was, dba, temp 등등) |  |  |  |  |  |  |  |
|  | 1000 ~ 1499 | temp | 1000 | 기간한정 임시 |  |  | → 계정명과 동일 그룹명은 UID와 동일하게 생성 |  |  |  |  |  |  |  |
| 운영자 | 1501 ~ 1699 | opa | 1500 | 시스템운영 |  |  |  |  |  |  |  |  |  |  |
| 개발자 | 1701 ~ 1999 | dev | 1700 | 개발운영 |  |  |  |  |  |  |  |  |  |  |
| WEB | 2001 ~ 2099 | web | 2000 |  |  |  |  |  |  |  |  |  |  |  |
| WAS | 2101 ~ 2199 | was | 2100 |  |  |  |  |  |  |  |  |  |  |  |
| DBMS | 2201 ~ 2299 | dba | 2200 |  |  |  |  |  |  |  |  |  |  |  |
| 기타솔루션 | 2301 ~ 3999 | bbpadm | 2500 | 솔루션 요구 그룹 |  |  |  |  |  |  |  |  |  |  |
|  |  | sftpsrv | 2510 | sftp 관련 그룹 |  |  |  |  |  |  |  |  |  |  |
|  |  | bbpanaly | 2400 | 분석 솔루션 그룹 |  |  |  |  |  |  |  |  |  |  |
| 플랫폼SW | 4001 ~ 4999 | platform | 4000 | 솔루션 요구 그룹 |  | ● SFTP그룹 - sftpsrv(4000),,, ● 관리AP그룹 - bbpadm(4010),,, |  |  |  |  |  |  |  |  |
| 연구자(LDAP) | 10001 ~ | research | 10000 | LDAP 연구자 공통 |  | ※ OS 계정 UID/GID 절대 사용금지 | ● K8S에서 Ldap 사용할 경우 희귀질환도 편입 |  |  |  |  |  |  |  |
| 연구자(LDAP) |  | slurm_research | 12000 | LDAP Slurm 접근 그룹 |  |  |  |  |  |  |  |  |  |  |
| 연구자(LDAP) |  | spark_research | 14000 | LDAP Spark 접근 그룹 |  |  |  |  |  |  |  |  |  |  |
| 연구자(LDAP) |  | k8s_resarch | 16000 | LDAP K8s 접근 그룹 |  |  |  |  |  |  |  |  |  |  |
| KOBIC(LDAP) | 20001 | kobic | 20000 | KOBIC 그룹 |  |  |  |  |  |  |  |  |  |  |
| 생산기관(LDAP) | 20{$n}01 | g_prod{$n} | 20{$n}00 | 각 생산기관별 그룹 |  |  |  |  |  |  |  |  |  |  |
| 희귀질환(LDAP) | 2{$n}001 | rare_disease{$n} | 2{$n}000 | 각 병원별 그룹 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | ※ sync, shutdown, halt 계정의 Shell은 /bin/false, 나머지 계정 중 Login 방지는 /sbin/nologin Shell을 적용 |  |  |  |  |  |  |  |
| BBP OS계정 목록 |  |  |  |  |  |  |  | ※ UID/GID 3001 이상은 OS에서 절대 사용금지(LDAP 전용) |  |  |  |  |  |  |
| 구분 | 용도 | 계정 |  | 그룹 |  | 홈디렉터리 | Shell | 솔루션(SW명) | 홈디렉터리 속성 |  |  |  |  |  |
|  |  | User | UID | Group | GID |  |  |  | Disk 영역 | 공유 |  |  |  |  |
| OS | Linux | root | 0 | root | 0 | /root | /bin/bash | Rocky Linux, Ubuntu Server | local | X |  |  |  |  |
| 인증/디렉터리 | OpenLDAP | ldap | 55 | ldap | 55 | /var/lib/ldap | /sbin/nologin | OpenLDAP | X | X |  |  |  |  |
| 기타솔루션 | DMBS 이중화 | hacluster | 189 | haclient | 189 | /usr/sbin/pacemakerd | /sbin/nologin | Pacemaker | X | X |  |  |  |  |
| 임시사용자 | 인프라구축사업자 | askanet | 1000 | askanet | 1000 | /home/askanet | /bin/bash | 구축사업자(사업기한 임시사용) | local | X |  |  |  |  |
| WEB | WEB Server | nginx | 2001 | was | 2100 | /app/nginx | /bin/bash | NGiNX | local | X | bgws001 | brpm001 |  |  |
| WAS | WAS | kistibbp | 2101 | was | 2100 | /app/back-end | /bin/bash | Undertow, Redmine, OpenJDK, Netty 등 | local | X |  |  |  |  |
| WAS | WAS | tomcat | 2102 | was | 2100 | /app/tomcat | /bin/bash | Apache Tomcat | local | X | bgws001 |  |  |  |
| DBMS | DBMS | postgres | 2201 | dba | 2200 | /app/postgresql | /bin/bash | PostgreSQL | local | X | bgdb001 |  |  |  |
| DBMS | DBMS | redis | 2202 | redis | 2202 | /app/redis | /bin/bash | Redis | local | X |  |  |  |  |
| DBMS | DBMS 스케줄러 | pgagent | 2203 | pgagent | 2203 | /app/pgagent | /bin/false | pgAgent | local | X | bgdb001 |  |  |  |
| 기타솔루션 | 사설 저장소 | nexus | 2311 | was | 2100 | /app/nexus | /bin/bash | Sonatype Nexus Repository | local | X | brpm001 |  |  |  |
| 기타솔루션 | 배포관리 | jenkins | 2321 | jenkins | 2321 | /app/jenkins | /bin/bash | Jenkins | local | X |  |  |  |  |
| 기타솔루션 | 형상관리 | git | 2322 | git | 2322 | /app/git | /bin/bash | Gitlab | local | X |  |  |  |  |
| 기타솔루션 | 형상관리 | gitlab-www | 2323 | gitlab-www | 2323 | /app/gitlab/nginx | /bin/false | Gitlab | X | X |  |  |  |  |
| 기타솔루션 | 형상관리 | gitlab-redis | 2324 | gitlab-redis | 2324 | /app/gitlab/redis | /bin/false | Gitlab | X | X |  |  |  |  |
| 기타솔루션 | 형상관리 | gitlab-psql | 2325 | gitlab-psql | 2325 | /app/gitlab/postgresql | /bin/bash | Gitlab | local | X |  |  |  |  |
| 기타솔루션 | 형상관리 | gitlab-prometheus | 2326 | gitlab-prometheus | 2326 | /app/gitlab/prometheus | /bin/bash | Gitlab | local | X |  |  |  |  |
| 기타솔루션 | Postfix(메일서버) | postfix | 2331 | postfix | 2331 | /app/postfix | /bin/bash | postfix | local | X |  |  |  |  |
| 기타솔루션 | fluentBit(메일서버) | fluent | 2332 | postfix fluent | 2331 2332 | /app/fluent-bit | /bin/bash | fluent | local | X |  |  |  |  |
| 기타솔루션 | 분석SW 계정 | analy | 2401 | bbpanaly | 2400 | /home/analy | /bin/bash | Conda, Annovar, plink, SnpEff 등 | local | X |  |  |  |  |
| 기타솔루션 | 내부Script/SFTP관리 | scradm | 2501 | bbpadm | 2500 | /home/scradm | /bin/bash | (AP) 내부 데이터전송(SFTP) 및 Script 실행/관리 | local | X |  |  |  |  |
| 기타솔루션 | 참여자연계(SFTP) | pcrubbp | 2511 | sftpsrv | 2510 | /data/import/rare_disease | /sbin/nologin | (AP) 참여자 데이터전송(SFTP) | lustre | △ |  |  |  |  |
| 기타솔루션 | 유전체전송(SFTP) | genobbp | 2512 | sftpsrv | 2510 | /gtran/BIO | /sbin/nologin | (AP) 유전체 데이터전송(SFTP) | lustre | △ | transfer002 | bgdb001(sftpuser1) |  |  |
| 플랫폼SW | 검색엔진 | elasticsearch | 4001 | elasticsearch | 4001 | /home/elasticsearch | /bin/bash | Elasticsearch | local | X |  |  |  |  |
| 플랫폼SW | 검색엔진(관리) | kibana | 4002 | kibana | 4002 | /app/kibana | /sbin/nologin | kibana | local | X |  |  |  |  |
| 플랫폼SW | Task Scheduler | slurm | 4011 | slurm | 4011 | /home/slurm | /bin/bash | SchedMD slurm workload manager | lustre | ○ | bvam001~002 | bvaw001~028 |  |  |
| 플랫폼SW | 데이터 분석 엔진 | spark | 4021 | spark | 4021 | /home/spark | /bin/bash | Apache Spark | lustre | ○ |  |  |  |  |
| 플랫폼SW | 컨테이너 이미지 레지스트리 | harbor | 4031 | harbor | 4031 | /app/data-harbor | /bin/bash | Harbor | local | X |  |  |  |  |
| BBP LDAP계정 목록 |  |  |  |  |  |  |  |  | ※ UID/GID 3001 이상은 OS에서 절대 사용금지(LDAP 전용) |  |  |  |  |  |
| 구분 | 용도 | 계정 |  | 그룹 |  | 설명 | 홈디렉터리 | Shell | 홈디렉터리 속성 |  |  |  |  |  |
|  |  | User | UID | Group | GID |  |  |  | Disk 영역 | 공유 |  |  |  |  |
|  |  | ldaptest | 2000 |  | 2000 |  | /home/ldaptest | /bin/bash | lustre | O |  |  |  |  |
| 분석 | KOBIC | kobic | 20001 |  | 20000 | KOBIC | /home/kobic | /bin/bash | lustre | O |  |  |  |  |
| 분석 | 유전체생산기관1 | gd1 | 20101 | g_prod1 | 20100 | 유전체생산기관1 | /home/gd1 | /bin/bash | lustre | O |  |  |  |  |
| 분석 | 유전체생산기관2 | gd2 | 20201 | g_prod2 | 20200 | 유전체생산기관2 | /home/gd2 | /bin/bash | lustre | O |  |  |  |  |
| 분석 | 유전체생산기관3 | gd3 | 20301 | g_prod3 | 20300 | 유전체생산기관3 | /home/gd3 | /bin/bash | lustre | O |  |  |  |  |
| 분석 | 유전체생산기관4 | gd4 | 20401 | g_prod4 | 20400 | 유전체생산기관4 | /home/gd4 | /bin/bash | lustre | O |  |  |  |  |
