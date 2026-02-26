# Postgresql 설치(redmine 전용)

1. Postgresql 설치(오프라인 설치)
    1. 설치파일 다운로드
    - postgresql17-libs-17.4-1PGDG.rhel8.x86_64.rpm
    - postgresql17-17.4-1PGDG.rhel8.x86_64.rpm
    - postgresql17-server-17.4-1PGDG.rhel8.x86_64.rpm
    - postgresql17-contrib-17.4-1PGDG.rhel8.x86_64.rpm(암호화 모듈)
    - postgresql17-devel-17.4-1PGDG.rhel8.x86_64.rpm(기능 확장용, Debug)
    - pgagent_17-4.2.2-3.rhel8.x86_64.rpm(Job Schedule)
    - pgagent_17-4.2.3-1PGDG.rhel8.x86_64.rpm(Job Schedule)
    - pg_hint_plan17-1.6.1-1.pg17.rhel8.x86_64.rpm
    
    2)설치 진행
    
    - yum localinstall --allowerasing postgresql17-libs-17.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall --allowerasing postgresql17-17.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall --allowerasing postgresql17-server-17.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall --allowerasing postgresql17-contrib-17.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall --allowerasing postgresql17-devel-17.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall pg_hint_plan17-1.6.1-1.pg17.rhel8.x86_64.rpm
    - cd /usr/pgsql-17/bin/
    - postgresql-17-setup initdb
    - systemctl enable postgresql-17.service(서비스 등록)
    - systemctl start postgresql-17.service(서비스 실행)
    - systemctl stop postgresql-17.service(서비스 중지)
    - cd /usr/pgsql-17/bin/ 로 이동하여 postgresql.conf 파일에서 전체 접속, Port 정보변경(Port 번호는 4자리 이상으로 설정해야함)
    - cd /usr/pgsql-17/bin/ 로 이동하여 pg_hba.conf 파일에서 모든 IP 접속이 가능하도록 설정(**host dbname admin 0.0.0.0/0 )**
    - su - postgres 접속 후 psql -U postgres —port=설정포트 로 접속
    - 암호화 모듈 : create extension pgcrypto;
    - DB Link 모듈 : create extension dblink; postgres_fdw extension추가(create extension postgres_fdw Schema public;)
    - PG Hint 설정: cd /usr/pgsql-17/bin/ 로 이동하여 postgresql.conf 파일 shared_preload_libraries = ‘pg_hint_plan’ 입력, 확장설치 CREATE EXTENSION pg_hint_plan;
    - PgAgent : systemctl enable pgagent_17.servce
    - ice systemctl start pgagnet_17.service
        
        ```
          systemctl status pgagent_17.service
        
        ```
        
        방화벽 15432 port 추가
        
    - systemctl stop postgresql-17.service
    - systemctl start postgresql-17.service

redmine 용 postgersql 설치

1. rpm 파일을 이용한 설치
- rpm -ivh postgresql17-libs-17.4-1PGDG.rhel8.x86_64.rpm postgresql17-17.4-1PGDG.rhel8.x86_64.rpm postgresql17-server-17.4-1PGDG.rhel8.x86_64.rpm
- sudo /usr/pgsql-17/bin/postgresql-17-setup initdb —클러스터 초기
- sudo systemctl start postgresql-17
sudo systemctl enable postgresql-17
sudo systemctl status postgresql-17
1. 접속 설정
- /var/lib/pgsql/17/data/postgresql.conf
    - listen_addresses = '*’
- /var/lib/pgsql/17/data/pg_hba.conf
    - 
    
    | **타입** | **데이터베이스** | **사용자** | **주소** | **인증 방식** |
    | --- | --- | --- | --- | --- |
    | `local` | `all` | `all` |  | `scram-sha-256` |
    | `host` | `all` | `all` | `127.0.0.1/32` | `scram-sha-256` |

systemctl restart postgresql-17

1. redmine 용 DB 설
- sudo -u postgres psql
- CREATE USER redmine WITH PASSWORD ‘redmine12#$';
CREATE DATABASE redminedb OWNER redmine ENCODING 'UTF8';