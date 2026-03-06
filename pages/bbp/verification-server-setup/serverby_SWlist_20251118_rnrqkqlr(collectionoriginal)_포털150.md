# 포털(150)

| 번호 | 영역 | 업무명 | 호스트명 | SW 정보 |  |  |  |  |  |  |  |  |  | 설치 담당 | 구성 담당 | 비고 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | 구분 | SW명 | 버전 | 계정 | 그룹 | 설치경로 | 로그경로 | 환경파일 | 사용port | 사용port 용도 |  |  |  |
| 1 | 포털 | GIMS WAS #1 | bgws001 | WAS | Tomcat | 9.0.97 | tomcat | was | /app/tomcat | /logs/tomcat | /app/tomcat/conf |  |  | 펜타시스템 | 인실리코젠 |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was |  |  |  |  |  | 펜타시스템 | 인실리코젠 |  |
| 2 | 포털 | GIMS WAS #2 | bgws002 | WAS | Tomcat | 9.0.97 | tomcat | was | /app/tomcat | /logs/tomcat | /app/tomcat/conf |  |  | 펜타시스템 | 인실리코젠 |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was |  |  |  |  |  | 펜타시스템 | 인실리코젠 |  |
| 3 | 포털 | 관리포털 WAS #1 | bmws001 | SDK | OpenJDK | 17.0.16 | kistibbp | was |  |  |  |  |  | 펜타시스템 | 솔리데오 |  |
|  |  |  |  | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-manger.jar /app/back-end/bbp-smeta.jar | /app/back-end/logs | - | tcp_8082 | 관리포털 메인 | 솔리데오 | 솔리데오 |  |
|  |  |  |  | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  |  |  |  |
| 4 | 포털 | 관리포털 WAS #2 | bmws002 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf | tcp_9002 | 관리포털 메인 | 펜타시스템 | 솔리데오 |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was |  |  |  |  |  | 펜타시스템 | 솔리데오 |  |
|  |  |  |  | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-manger.jar /app/back-end/bbp-smeta.jar | /app/back-end/logs | - | tcp_8082 | 관리포털 메인 | 솔리데오 | 솔리데오 |  |
| 5 | 포털 | 연구포털WAS #1 | brws001 | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-research.jar | /app/back-end/logs | - | tcp_9001 | 연구포털 메인 | 솔리데오 | 인실리코젠 |  |
|  |  |  |  | HPC 스케줄러 | Slurm Workload Manager |  | slurm | slurm |  |  |  |  |  | 펜타시스템 | 인실리코젠 |  |
| 6 | 포털 | 연구포털WAS #2 | brws002 | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-research.jar | /app/back-end/logs | - | tcp_9001 | 연구포털 메인 | 솔리데오 | 인실리코젠 |  |
|  |  |  |  | HPC 스케줄러 | Slurm Workload Manager |  | slurm | slurm |  |  |  |  |  | 펜타시스템 | 인실리코젠 |  |
| 7 | 포털 | 연구포털WAS #3 | brws003 | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-research.jar | /app/back-end/logs | - | tcp_9001 | 연구포털 메인 | 솔리데오 | 인실리코젠 |  |
|  |  |  |  | HPC 스케줄러 | Slurm Workload Manager |  | slurm | slurm |  |  |  |  |  | 펜타시스템 | 인실리코젠 |  |
| 8 | 포털 | 연구포털WAS #4 | brws004 | WAS | Undertow | 2.2.24.Final | kistibbp | was | /app/back-end/bbp-research.jar | /app/back-end/logs | - | tcp_9001 | 연구포털 메인 | 솔리데오 | 인실리코젠 |  |
|  |  |  |  | HPC 스케줄러 | Slurm Workload Manager |  | slurm | slurm |  |  |  |  |  | 펜타시스템 | 인실리코젠 |  |
| 9 | 포털 | 유전체브라우저 | bgbs001 | WEB/WAS | docker | 28.5.1 | root | root |  |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
| 10 | 포털 | 웹분석툴 Master #1 | bwam001 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |
| 11 | 포털 | 웹분석툴 Master #2 | bwam002 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |
| 12 | 포털 | 워크플로우관리(참조DB) | bwfm001 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  |  |  |  |
|  |  |  |  | 분석SW | Galaxy |  |  |  | /app/galaxy | /app/galaxy/database/log/ | /app/galaxy/config/ |  |  | 인실리코젠 | 인실리코젠 | 2차년도 구축대상 (변경가능) |
|  |  |  |  | 분석SW | toolshed |  |  |  | /app/galaxy/shed_tools | /app/galaxy/database/log/ | /app/galaxy/config/ |  |  | 인실리코젠 | 인실리코젠 | 2차년도 구축대상 (변경가능) |
|  |  |  |  | DBMS | PostgreSQL | 15 | postgre | dba | /app/postgresql | /logs/postgresql | /var/lib/pgsql/data/ |  |  | 펜타시스템 | 인실리코젠 | 2차년도 구축대상 (변경가능) - LDAP 연계 여부에 따라 설치 불필요 할 수 있음 |
| 13 | 포털 | 웹분석툴 Node #1 | bwan001 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  | ~/.condarc |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Java | 17 |  |  | /app/conda/env/java |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | python | 3.11 |  |  | /app/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Exomiser | 14.0.0 |  |  | /app/exomiser |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
| 14 | 포털 | 웹분석툴 Node #2 | bwan002 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  | ~/.condarc |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Java | 17 |  |  | /app/conda/env/java |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | python | 3.11 |  |  | /app/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Exomiser | 14.0.0 |  |  | /app/exomiser |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
| 15 | 포털 | 웹분석툴 Node #3 | bwan003 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  | ~/.condarc |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Java | 17 |  |  | /app/conda/env/java |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | python | 3.11 |  |  | /app/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Exomiser | 14.0.0 |  |  | /app/exomiser |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
| 16 | 포털 | 웹분석툴 Node #4 | bwan004 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  | ~/.condarc |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Java | 17 |  |  | /app/conda/env/java |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | python | 3.11 |  |  | /app/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Exomiser | 14.0.0 |  |  | /app/exomiser |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
| 17 | 포털 | 통합검색 전처리 #1 | bisp001 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  | ~/.condarc |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | SnpEff |  |  |  | /app/conda/env/snpeff |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Annovar |  |  |  | /app/annovar |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | VEP |  |  |  | /app/conda/env/vep |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Python | 3.11 |  |  | /app/conda/env/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | bcftools |  |  |  | /app/conda/env/bcftools |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
| 18 | 포털 | 통합검색 전처리 #2 | bisp002 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | SnpEff |  |  |  | /app/conda/env/snpeff |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Annovar |  |  |  | /app/annovar |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | VEP |  |  |  | /app/conda/env/vep |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Python | 3.11 |  |  | /app/conda/env/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | bcftools |  |  |  | /app/conda/env/bcftools |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
| 19 | 포털 | 통합검색 전처리 #3 | bisp003 | HPC 스케줄러 | Slurm Workload Manager | 20.11.9 | slurm | slurm |  |  |  |  |  | 아스카넷 | KOBIC | (구)워크플로우 관리 |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | SnpEff |  |  |  | /app/conda/env/snpeff |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Annovar |  |  |  | /app/annovar |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | VEP |  |  |  | /app/conda/env/vep |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | Python | 3.11 |  |  | /app/conda/env/python |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
|  |  |  |  | 분석SW | bcftools |  |  |  | /app/conda/env/bcftools |  |  |  |  | 인실리코젠 | 인실리코젠 |  |
| 20 | 포털 | 통합검색 Master #1 | bism001 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  | 펜타시스템 | 펜타시스템 |  |
|  |  |  |  | 검색엔진(관리) | Kibana | 8.13.4 | elasticsearch | elasticsearch | /app/kibana | /logs/kibana | /app/kibana/conf/kibana.yml |  |  | 펜타시스템 | 펜타시스템 |  |
| 21 | 포털 | 통합검색 Master #2 | bism002 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  | 펜타시스템 | 펜타시스템 |  |
| 22 | 포털 | 통합검색 Master #3 | bism003 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  | 펜타시스템 | 펜타시스템 |  |
| 23 | 포털 | 통합검색 Node #1 | bisn001 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  | 펜타시스템 | 펜타시스템 |  |
| 24 | 포털 | 통합검색 Node #2 | bisn002 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 25 | 포털 | 통합검색 Node #3 | bisn003 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 26 | 포털 | 통합검색 Node #4 | bisn004 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 27 | 포털 | 통합검색 Node #5 | bisn005 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 28 | 포털 | 통합검색 Node #6 | bisn006 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 29 | 포털 | 통합검색 Node #7 | bisn007 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 30 | 포털 | 통합검색 Node #8 | bisn008 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 31 | 포털 | 통합검색 Node #9 | bisn009 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 32 | 포털 | 통합검색 Node #10 | bisn010 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 33 | 포털 | 통합검색 Node #11 | bisn011 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 34 | 포털 | 통합검색 Node #12 | bisn012 | 검색엔진 | Elasticsearch | 8.13.4 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |
| 35 | 포털(DB) | 통합DB #1 | bidb001 | DBMS | PostgreSQL | 17.6 | postgres | postgres | /app/postgresql | /logs/postgresql | /var/lib/pgsql/17/data/postgresql.conf | tcp_15432 | DBMS 접근포트 | 펜타시스템 | 솔리데오 |  |
|  |  |  |  | DBMS | Pacemaker | 2.1.7 | hacluster | haclient | /usr/sbin/pacemakerd | /logs/pacemaker | /etc/sysconfig/pacemaker /etc/corosync/corosync.conf | tcp_2224 udp_5405 udp_623 | pcsd 클러스터 제어 클러스터 메시징 IPMI STONITH | 펜타시스템 | 펜타시스템 |  |
|  |  |  |  | DBMS | pgagent | 4.2.3 | postgres | postgres | /app/pgagent | /logs/pgagent | /etc/pgagent/pgagent_17.conf | - |  | 펜타시스템 | 솔리데오 | kistibbpdb/pgagent (schema pgagent 생성필요) |
|  |  |  |  | DBMS | pg_hint_plan | 17 | postgres | postgres | postgresql lib파일로 설치됨 |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/extensions (schema extensions 생성필요) |
|  |  |  |  | DBMS | pg_jobmon | 1.4.1 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/jobmon (schema jobmon 생성필요) |
|  |  |  |  | DBMS | pg_cron | 1.6.7 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/cron (schema cron 생성필요) |
|  |  |  |  | DBMS | pg_dbms_job | 1.5.0 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/public |
| 36 | 포털(DB) | 통합DB #2 | bidb002 | DBMS | PostgreSQL | 17.6 | postgres | postgres | /app/postgresql | /logs/postgresql | /var/lib/pgsql/17/data/postgresql.conf | tcp_15432 | DBMS 접근포트 | 펜타시스템 | 솔리데오 |  |
|  |  |  |  | DBMS | Pacemaker | 2.1.7 | hacluster | haclient | /usr/sbin/pacemakerd | /logs/pacemaker | /etc/sysconfig/pacemaker /etc/corosync/corosync.conf | tcp_2224 udp_5405 udp_623 | pcsd 클러스터 제어 클러스터 메시징 IPMI STONITH | 펜타시스템 | 펜타시스템 |  |
|  |  |  |  | DBMS | pgagent | 4.2.3 | postgres | postgres | /app/pgagent | /logs/pgagent | /etc/pgagent/pgagent_17.conf | - |  | 펜타시스템 | 솔리데오 | kistibbpdb/pgagent (schema pgagent 생성필요) |
|  |  |  |  | DBMS | pg_hint_plan | 17 | postgres | postgres | postgresql lib파일로 설치됨 |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/extensions (schema extensions 생성필요) |
|  |  |  |  | DBMS | pg_jobmon | 1.4.1 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/jobmon (schema jobmon 생성필요) |
|  |  |  |  | DBMS | pg_cron | 1.6.7 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/cron (schema cron 생성필요) |
|  |  |  |  | DBMS | pg_dbms_job | 1.5.0 | postgres | postgres |  |  |  |  |  | 펜타시스템 | 솔리데오 | kistibbpdb/public |
| 37 | 포털(DB) | 참여자연계DB | bpdb001 | DBMS | PostgreSQL | 17.6 | postgres | dba | /app/postgresql | /logs/postgresql | /var/lib/pgsql/data |  |  | 펜타시스템 | 솔리데오 |  |
