# DB 현행화 작업

전작업

1. bio 스키마 dump
pg_dump -U bbpown -d kistibbpd -n bio > bio_full_tables2.sql
검증영역 작업
2. bio 스키마 rename
3. bio 스키마 생성
CREATE SCHEMA bio AUTHORIZATION bbpapp;
REVOKE CREATE ON SCHEMA bio FROM bbpapp;
REVOKE CREATE ON SCHEMA stdm FROM bbpapp;
GRANT USAGE ON SCHEMA bio TO bbpsvc;
ALTER ROLE bbpapp SET search_path = bio, stdm, public;
ALTER ROLE bbpsvc SET search_path = bio, stdm, public;
4. bio 스키마에 dump 파일 import
    
    psql -U bbpown -d kisti_bbp_db -p 15432 -c "SET session_replication_role = 'replica';" -f bio_full_tables.sql
    
5. 테이블 스페이스 지정

[테이블스페이스지정](db-sync/INDEX.md)

[테이블 스페이스 지정 2](db-sync/table-space-assign-2.md)