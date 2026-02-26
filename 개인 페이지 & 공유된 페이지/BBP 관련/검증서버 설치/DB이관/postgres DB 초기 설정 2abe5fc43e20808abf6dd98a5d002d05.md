# postgres DB 초기 설정

기동 명령어 pg_ctl -D /data/postgresql start

vi /data/postgresql/postgresql_bbp.conf 파일에서

로그경로 설정 및 파일 설정

listen_addresses = '*'
port = 15432
max_connections = 300

# Logging

log_destination = 'csvlog'
log_directory = '/logs/postgresql'
log_filename = 'postgresql-%Y-%m-%d'
log_min_duration_statement = 100
log_connections = on
log_disconnections = on
log_error_verbosity = default
log_hostname = off
log_line_prefix = '%m [%p] %u@%d %r'

# Autovacuum

autovacuum = on
autovacuum_max_workers = 5
autovacuum_naptime = 30s
autovacuum_vacuum_threshold = 200
autovacuum_vacuum_scale_factor = 0.05
autovacuum_vacuum_insert_threshold = 500
autovacuum_vacuum_insert_scale_factor = 0.05
autovacuum_analyze_threshold = 20
autovacuum_analyze_scale_factor = 0.02
autovacuum_vacuum_cost_delay = 2ms
autovacuum_vacuum_cost_limit = -1

# Timeouts

statement_timeout = 600000
lock_timeout = 30000
idle_in_transaction_session_timeout = 300000
deadlock_timeout = 1s

# Locale/Encoding

lc_messages = 'C'
client_encoding = 'UTF8'

- shared_preload_libraries = 'pg_stat_statements, pg_buffercache, pg_prewarm, pg_hint_plan’

drop database kisti_bbp_db;

CREATE DATABASE kisti_bbp_db
WITH
OWNER = postgres -- Or specify another superuser if needed
TEMPLATE = template0
ENCODING = 'UTF8'
LC_COLLATE = 'ko_KR.utf8' -- Adjust collation based on your locale needs
LC_CTYPE = 'ko_KR.utf8' -- Adjust ctype based on your locale needs
TABLESPACE = pg_default
CONNECTION LIMIT = -1;

CREATE DATABASE gims2025
WITH
OWNER = postgres -- Or specify another superuser if needed
TEMPLATE = template0
ENCODING = 'UTF8'
LC_COLLATE = 'ko_KR.utf8' -- Adjust collation based on your locale needs
LC_CTYPE = 'ko_KR.utf8' -- Adjust ctype based on your locale needs
TABLESPACE = pg_default
CONNECTION LIMIT = -1;

CREATE ROLE bbpown WITH
LOGIN
NOSUPERUSER
INHERIT
NOCREATEDB
NOCREATEROLE
NOREPLICATION
PASSWORD 'bbpown12#$'; -- Replace with a strong password!

CREATE ROLE bbpapp WITH
LOGIN
NOSUPERUSER
INHERIT
NOCREATEDB
NOCREATEROLE
NOREPLICATION
PASSWORD 'bbpapp12#$'; -- Replace with a strong password!

CREATE ROLE bbpsvc WITH
LOGIN
NOSUPERUSER
INHERIT
NOCREATEDB
NOCREATEROLE
NOREPLICATION
PASSWORD 'bbpapp12#$'; -- Replace with a strong password!

GRANT CONNECT ON DATABASE kisti_bbp_db TO bbpown;
GRANT CONNECT ON DATABASE kisti_bbp_db TO bbpapp;

GRANT CONNECT ON DATABASE kisti_bbp_db TO bbpsvc;

psql -p 15432 -d kisti_bbp_db 로 접속 후

- - bio, stdm
CREATE SCHEMA IF NOT EXISTS bio AUTHORIZATION bbpapp;
CREATE SCHEMA IF NOT EXISTS stdm AUTHORIZATION bbpapp;

REVOKE CREATE ON SCHEMA bio  FROM bbpapp;
REVOKE CREATE ON SCHEMA stdm FROM bbpapp;

- ALTER ROLE bbpown WITH SUPERUSER;
- GRANT USAGE ON SCHEMA bio  TO bbpsvc;
GRANT USAGE ON SCHEMA stdm TO bbpsvc;

CREATE SCHEMA IF NOT EXISTS pgagent  AUTHORIZATION bbpown;
CREATE SCHEMA IF NOT EXISTS cron     AUTHORIZATION bbpown;
CREATE SCHEMA IF NOT EXISTS jobmon   AUTHORIZATION bbpown;

테이블 스페이스 생성

mkdir /data/postgresql/pg_ts
mkdir /data/pg_ts/ts_bio_data

mkdir /data/pg_ts/ts_bio_idx
mkdir /data/pg_ts/ts_stdm_data
mkdir /data/pg_ts/ts_stdm_idx

테이블 스페이스 등록

<sql>
-- bio schema용
CREATE TABLESPACE ts_bio_data LOCATION '/data/pg_ts/ts_bio_data';
CREATE TABLESPACE ts_bio_idx  LOCATION '/data/pg_ts/ts_bio_idx';

- - stdm schema용
CREATE TABLESPACE ts_stdm_data LOCATION '/data/pg_ts/ts_stdm_data';
CREATE TABLESPACE ts_stdm_idx LOCATION '/data/pg_ts/ts_stdm_idx';

점검

SELECT n.nspname AS schema,
c.relname AS object,
CASE c.relkind
WHEN 'r' THEN 'table'
WHEN 'i' THEN 'index'
ELSE c.relkind::text
END AS type,
COALESCE(t.spcname, 'pg_default') AS tablespace
FROM pg_class c
JOIN pg_namespace n ON n.oid = c.relnamespace
LEFT JOIN pg_tablespace t ON c.reltablespace = t.oid
WHERE n.nspname IN ('bio', 'stdm')
ORDER BY n.nspname, type, c.relname;

2-2. 기본권한 자동설정 스크립트

<sql>
-- =============================================================
-- ■  기본권한 자동 설정 (Default Privileges)
-- 목적: 새로운 객체 생성 시 동일 권한 자동 부여
-- 작성자: ChatGPT (for JEONG JAEHONG)
-- =============================================================

- - 1. 스키마별 기본권한 설정 (bbpapp이 생성하는 객체 기준)
-- 적용 스키마: public, bio, stdm, dev, tmp

DO $$
DECLARE
s TEXT;
BEGIN
FOR s IN SELECT unnest(ARRAY['public','bio','stdm'])
LOOP
-- 테이블: DML 권한 자동 부여 (bbpsvc)
EXECUTE format($f$ ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO bbpsvc; $f$, s);

---

- - 시퀀스: 조회 및 사용 권한 자동 부여 (bbpsvc)
EXECUTE format($f$
ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
GRANT USAGE, SELECT ON SEQUENCES TO bbpsvc;
$f$, s);

```
                -- -----------------------------------------------------
-- 함수 및 프로시저: 실행 권한 자동 부여 (bbpsvc)
EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
                    GRANT EXECUTE ON FUNCTIONS TO bbpsvc;
                        $f$, s);

                -- -----------------------------------------------------
-- 사용자 정의 타입: 사용 권한 자동 부여 (bbpsvc)
EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
                    GRANT USAGE ON TYPES TO bbpsvc;
                        $f$, s);
    END LOOP;

```

END$$;

2-3. 실행 가이드
1) bbpown 또는 bbpapp 계정으로 로그인
psql -U bbpown -d <database_name>
2) 위 스크립트 전체를 실행
- 복사 후 붙여넣기
scp default_privileges_bbpapp.sql [postgres@192.168.0.10](mailto:postgres@192.168.0.10):/home/postgres/
ls -l /home/postgres/default_privileges_bbpapp.sql
psql -p 15432 -U bbpown -d kisti_bbp_db -f /data/pg_ts/default_bbpapp.sql
( 내부 명령:  \i /home/postgres/default_privileges_bbpapp.sql)

```
   3) 적용 확인
   psql 접속 후 \ddp 실행
 
```

extension 생성

CREATE EXTENSION IF NOT EXISTS pg_stat_statements;
CREATE EXTENSION IF NOT EXISTS pg_trgm schema stdm;
CREATE EXTENSION IF NOT EXISTS pg_buffercache;
CREATE EXTENSION IF NOT EXISTS pg_prewarm;
CREATE EXTENSION IF NOT EXISTS dblink;
CREATE EXTENSION IF NOT EXISTS postgres_fdw;
CREATE EXTENSION IF NOT EXISTS file_fdw;

- - Job 관련
CREATE EXTENSION IF NOT EXISTS pgagent SCHEMA pgagent;
CREATE EXTENSION IF NOT EXISTS pg_cron SCHEMA cron;
CREATE EXTENSION IF NOT EXISTS pg_jobmon SCHEMA jobmon;

CREATE EXTENSION IF NOT EXISTS pg_hint_plan;

pg_restore -L toc.list -h 192.168.130.85 -p 15432 -d kisti_bbp_db -U bbpown -j4 -e --no-owner --role=bbpown -n stdm -n bio /data/pg_ts/dump-202511171942.backup

[이관 전 점검](postgres%20DB%20%EC%B4%88%EA%B8%B0%20%EC%84%A4%EC%A0%95/%EC%9D%B4%EA%B4%80%20%EC%A0%84%20%EC%A0%90%EA%B2%80%202aee5fc43e2080578741c084b224c21d.md)

drop database kisti_bbp_db;