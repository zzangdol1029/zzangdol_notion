# DEVELOPE PC2 Postgresql Setting

날짜: 2025년 2월 10일

1. Postgresql 설치(오프라인 설치)
    
     1) 설치파일 다운로드 
    
    - postgresql16-libs-17.4-1PGDG.rhel8.x86_64.rpm
    - postgresql16-16.4-1PGDG.rhel8.x86_64.rpm
    - postgresql16-server-16.4-1PGDG.rhel8.x86_64.rpm
    - postgresql16-contrib-16.4-1PGDG.rhel8.x86_64.rpm(암호화 모듈)
    - postgresql16-devel-16.4-1PGDG.rhel8.x86_64.rpm(기능 확장용, Debug)
    - pgagent_16-4.2.2-3.rhel8.x86_64.rpm(Job Schedule)
    - pgagent_16-4.2.3-1PGDG.rhel8.x86_64.rpm(Job Schedule)
    - pg_hint_plan16-1.6.1-1.pg16.rhel8.x86_64.rpm
    
    2)설치 진행
    
    - yum localinstall --allowerasing postgresql16-libs-16.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall --allowerasing postgresql16-16.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall --allowerasing postgresql16-server-16.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall --allowerasing postgresql16-contrib-16.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall --allowerasing postgresql16-devel-16.4-1PGDG.rhel8.x86_64.rpm
    - yum localinstall pg_hint_plan16-1.6.1-1.pg16.rhel8.x86_64.rpm
    - cd /usr/pgsql-16/bin/
    - postgresql-16-setup initdb
    - systemctl enable postgresql-16.service(서비스 등록)
    - systemctl start postgresql-16.service(서비스 실행)
    - systemctl stop postgresql-16.service(서비스 중지)
    - cd /usr/pgsql-16/bin/ 로 이동하여 postgresql.conf 파일에서 전체 접속, Port 정보변경(Port 번호는 4자리 이상으로 설정해야함)
    - cd /usr/pgsql-16/bin/ 로 이동하여 pg_hba.conf 파일에서 모든 IP 접속이 가능하도록 설정(**host    dbname             admin            0.0.0.0/0   )**
    - su - postgres 접속 후 psql -U postgres —port=설정포트 로 접속
    - 암호화 모듈 : create extension pgcrypto;
    - DB Link 모듈 : create extension dblink;  postgres_fdw extension추가(create extension postgres_fdw Schema public;)
    - PG Hint 설정: cd /usr/pgsql-16/bin/ 로 이동하여 postgresql.conf 파일 shared_preload_libraries = ‘pg_hint_plan’  입력, 확장설치 CREATE EXTENSION pg_hint_plan;
    - PgAgent : systemctl enable pgagent_16.servce
    - ice  systemctl start pgagnet_16.service
        
            systemctl status pgagent_16.service
        
        방화벽 15432 port 추가
        
    - systemctl stop postgresql-16.service
    - systemctl start postgresql-16.service
        
        
    

/usr/bin/pgagent_17 -s /var/log/pgagent_17.log hostaddr=127.0.0.1 dbname=kistibbpd user=bbpown port=15432

postgres  271813       1  0 16:55 pts/0    00:00:00 ./pgagent_17 hostaddr=127.0.0.1 dbname=kistibbpd user=bbpown
pgagent   271866       1  0 16:56 ?        00:00:00 /usr/bin/pgagent_17 -s /var/log/pgagent_17.log hostaddr=127.0.0.1 dbname=kistibbpd user=bbpown port=15432