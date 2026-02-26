# Postgresql 설치

1. sudo apt update
2. sudo apt install postgresql-17

1. sudo systemctl status postgresql

인코딩 파일 설치

sudo apt-get update
sudo apt-get install language-pack-ko
sudo locale-gen ko_KR.utf8
sudo update-locale

Postgresql 설정 작업

- conf 파일 설정
1. cd /etc/postgresql/17/main/
2. vi postgresql.conf
    
    listen_addresses = '*'
    port = 15432
    
3. pg_hba.conf
    
    host all all 0.0.0.0/0
    

       

- DB 및 계정 생성 작업
1. psql 접속 후
2. 
- - Create the database
CREATE DATABASE solmetad
WITH
OWNER = postgres -- Or specify another superuser if needed
TEMPLATE = template0
ENCODING = 'UTF8'
LC_COLLATE = 'ko_KR.utf8' -- Adjust collation based on your locale needs
LC_CTYPE = 'ko_KR.utf8' -- Adjust ctype based on your locale needs
TABLESPACE = pg_default
CONNECTION LIMIT = -1;
- - Create the soldba user (role)
CREATE ROLE soldba WITH
LOGIN
NOSUPERUSER
INHERIT
NOCREATEDB
NOCREATEROLE
NOREPLICATION
PASSWORD 'soldba12#$'; -- Replace with a strong password!
- - Create the solapp user (role)
CREATE ROLE solapp WITH
LOGIN
NOSUPERUSER
INHERIT
NOCREATEDB
NOCREATEROLE
NOREPLICATION
PASSWORD 'solapp12#$'; -- Replace with a strong password!

—생성한 db로 접속 및 권한 설정

- CREATE SCHEMA stdm AUTHORIZATION soldba;
- - Grant privileges (Example: Grant connect privilege on the database)
GRANT CONNECT ON DATABASE solmetad TO soldba;
GRANT CONNECT ON DATABASE solmetad TO solapp;
- ALTER ROLE soldba WITH SUPERUSER;

---

—Extension 활성화를 위한 config 파일 설정

1. cd /etc/postgresql/17/main/
2. vi postgresql.conf
- shared_preload_libraries = 'pg_stat_statements, pg_buffercache, pg_prewarm, pg_hint_plan’

—Extension 생성

CREATE EXTENSION IF NOT EXISTS dblink;
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION pg_stat_statements;
CREATE EXTENSION pg_buffercache;
CREATE EXTENSION pg_prewarm;
CREATE EXTENSION file_fdw;

/app/postgresql/share/extension

41  bin/pg_ctl -D /data/postgresql reload
43  bin/pg_ctl -D /data/postgresql reload
50  bin/pg_ctl -D /data/postgresql stop
51  bin/pg_ctl -D /data/postgresql start
54  bin/pg_ctl -D /data/postgresql stop
66  bin/pg_ctl -D /data/postgresql start
69  bin/pg_ctl -D /data/postgresql start
77  bin/pg_ctl -D /data/postgresql reload