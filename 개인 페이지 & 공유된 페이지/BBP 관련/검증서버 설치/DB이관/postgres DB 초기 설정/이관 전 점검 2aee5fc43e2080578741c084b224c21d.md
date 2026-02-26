# 이관 전 점검

PostgreSQL DB Migration Manual

본 문서는 PostgreSQL 데이터베이스 이관 작업을 위한 매뉴얼입니다.

---

A. 이관 전제조건 (A형)

1. PostgreSQL 서버 설치 완료 (새 서버)
2. Extension 모듈 설치 완료 (요구 모듈 전부)
3. 새 DB명: kisti_bbp_db (Source DB와 이름 다름)
4. Role/User, Schema 등은 복원 과정에서 처리

---

B. 이관 전제조건 (B형)

1. PostgreSQL 서버 설치 완료 (새 서버)
2. Extension 모듈 설치 완료 (요구 모듈 전부)
3. 새 DB 생성 완료: kisti_bbp_db
4. Role(User), Schema 생성 및 권한 정책 사전 적용 완료

---

공통 사항

- pgAgent Job은 데이터베이스 이관 후 수동 등록 (Source DB 동일하게
설정)
- pgAgent 로그 데이터는 이관하지 않음

---

1. 환경변수 및 환경파일 설정

postgresql.conf 주요 설정

```
port = 15432
listen_addresses = 'localhost,192.168.0.54'
shared_preload_libraries = 'pg_stat_statements,timescaledb,pg_cron'
log_destination = 'csvlog'
logging_collector = on
log_directory = '/home/postgres/log'
log_filename = 'postgresql-%Y-%m-%d'

```

.bash_profile

```
[ -f /etc/profile ] && source /etc/profile
PGDATA=/var/lib/pgsql/17/data
export PGDATA
[ -f /var/lib/pgsql/.pgsql_profile ] && source /var/lib/pgsql/.pgsql_profile

```

.pgsql_profile

```
# PostgreSQL Client 기본 접속값
export PGHOST=127.0.0.1
export PGPORT=15432
export PGDATABASE=kisti_bbp_db
export PGUSER=bbpown

```

.pg_service.conf

```
[local]
host=127.0.0.1
port=15432
dbname=kisti_bbp_db
user=bbpown

[loopback]
host=192.168.0.54
port=15432
dbname=kisti_bbp_db
user=bbpown

```

.pgpass

```
127.0.0.1:15432:kisti_bbp_db:bbpown:비밀번호
192.168.0.54:15432:kisti_bbp_db:bbpown:비밀번호

```

권한: chmod 600 ~/.pgpass

---

1. 확장 설치 (필수 모듈)
    
    CREATE EXTENSION IF NOT EXISTS pg_stat_statements;
    CREATE EXTENSION IF NOT EXISTS pg_trgm;
    CREATE EXTENSION IF NOT EXISTS uuid-ossp;
    CREATE EXTENSION IF NOT EXISTS pgcrypto;
    -- 필요 시
    CREATE EXTENSION IF NOT EXISTS postgis;
    CREATE EXTENSION IF NOT EXISTS timescaledb;
    CREATE EXTENSION IF NOT EXISTS pg_cron;
    

---

1. 롤/계정/권한 정책

Role 생성 예시

```
CREATE ROLE bbpown LOGIN SUPERUSER PASSWORD '********';
CREATE ROLE bbpapp LOGIN PASSWORD '********';
CREATE ROLE bbpsvc LOGIN PASSWORD '********';

```

권한 정책

- bbpown : Owner 권한 (DDL 권한 포함)
- bbpapp : APP DDL 권한 (dev/tmp schema)
- bbpsvc : CRUD + 함수 실행 권한

---

1. 스키마 생성 및 권한 정책
    
    CREATE SCHEMA bio AUTHORIZATION bbpown;
    CREATE SCHEMA stdm AUTHORIZATION bbpown;
    CREATE SCHEMA tmp AUTHORIZATION bbpapp;
    CREATE SCHEMA dev AUTHORIZATION bbpapp;
    

스키마 권한

```
GRANT USAGE ON SCHEMA bio, stdm, tmp, dev TO bbpsvc;
GRANT CREATE ON SCHEMA tmp, dev TO bbpapp;

```

---

1. 기본권한 자동설정 (ALTER DEFAULT PRIVILEGES)
    
    ALTER DEFAULT PRIVILEGES IN SCHEMA bio, stdm
    GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO bbpsvc;
    ALTER DEFAULT PRIVILEGES IN SCHEMA tmp, dev
    GRANT ALL ON TABLES TO bbpapp;
    

---

1. 백업 및 복원 절차

백업 (Source DB에서)
pg_dump -Fc -Z9 --exclude-extension=pgagent --exclude-extension=postgis --exclude-extension=timescaledb --exclude-extension=pg_stat_statements -f /home/postgres/backups/dump-$(date +%Y%m%d%H%M).backup kistibbpd

복원 (Target DB에서)
A형:
createdb -h 127.0.0.1 -p 15432 -U postgres kisti_bbp_db
pg_restore -h 127.0.0.1 -p 15432 -d kisti_bbp_db -U bbpown -j4 -e --no-owner --role=bbpown /home/postgres/backups/dump-YYYYMMDDHHMM.backup
B형:
pg_restore -h 127.0.0.1 -p 15432 -d kisti_bbp_db -U bbpown -j4 -e --no-owner --role=bbpown /data/pg_ts/dump-202511171942.backup

pg_restore -L toc.list -h 192.168.130.85 -p 15432 -d kisti_bbp_db -U bbpown -j4 -e --no-owner --role=bbpown **-n stdm -n bio** /data/pg_ts/dump-202511171942.backup

---

1. 컷오버 시퀀스 동기화 체크리스트
2. Source DB와 Target DB의 모든 시퀀스 값 점검:
SELECT sequence_schema, sequence_name, last_value FROM information_schema.sequences;
3. 필요 시 setval로 조정:
SELECT setval('schema.seq_name', (SELECT MAX(id) FROM schema.table)+1);

---

1. 데이터 무결성/성능 검증
- 무결성: 대표 테이블 count 비교
SELECT count(*) FROM schema.table;
- 성능: 주요 쿼리 실행계획 비교
EXPLAIN ANALYZE SELECT ...;

---

✅ 결론

- A형: DB만 새로 만든 후 데이터 복원 → Role/Schema는 복원 시 처리
- B형: DB/Role/Schema 미리 구성 후 데이터만 복원
- 공통: 확장은 대상 서버에서 직접 설치, pgagent job은 수동 등록

< end >

pg_restore -h 192.168.130.85 -p 15432 -d kisti_bbp_db -U bbpown -j4 -e --no-owner --role=bbpown /data/pg_ts/dump-202511171942.backup