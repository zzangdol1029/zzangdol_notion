# DB이관

[0000_1. 신규DB서버초기환경설정.txt](db-migration/0000_1._newDBserverinitenvconfig.txt)

[0000_2.PostgreSQL 신규 서버 초기 설정 단계별 체크리스트.txt](db-migration/0000_2.PostgreSQL_new_server_init_config_step-by-step_checklist.txt)

[0000_3.systemd_service_guide.txt](db-migration/0000_3.systemd_service_guide.txt)

[0001_postgresql.conf_정리.txt](db-migration/0001_postgresql.conf_notes.txt)

[0002_postgresql_bbp.conf_커스텀 설정 운영 매뉴얼.txt](db-migration/0002_postgresql_bbp.conf_custom_config_ops_manual.txt)

[0003_Extension_Package설치.txt](db-migration/0003_extension_packageinstall.txt)

[0005_PostgreSQL_pgAgent 운영 관련 파일 정리.txt](db-migration/0005_PostgreSQL_pgAgent_ops_related_file_notes.txt)

[0010_서버 로컬 ssh 접속, systemd, pgagent, connection 상태 등.txt](db-migration/0010_server_local_ssh_access_systemd_pgagent_connection_status_etc.txt)

[0020_bio_schema_migrate_runbook.txt](db-migration/0020_bio_schema_migrate_runbook.txt)

[0030_PostgreSQL DB Migration Manual.txt](db-migration/0030_PostgreSQL_DB_Migration_Manual.txt)

[0110_postgresql_migration_manual_full_detailed.txt](db-migration/0110_postgresql_migration_manual_full_detailed.txt)

[0120_postgresql_migration_manual_full_detailed.docx](db-migration/0120_postgresql_migration_manual_full_detailed.docx)

[0130_postgresql_migration_manual_full_detailed.html](db-migration/0130_postgresql_migration_manual_full_detailed.html)

[default_privileges_bbpapp.sql](db-migration/default_privileges_bbpapp.sql)

[잡스케쥴러 현황 (JOB현황)](db-migration/job-scheduler-status_JOB현황.md) · [실행 쉘파일](db-migration/job-scheduler-status_실행%20쉘파일.md)

[설정](db-migration/config.md)

192.168.130.85

15432 : kisti_bbp_db

bbpapp / bbpapp12#$

bbpown / bbpown12#$

[postgres DB 초기 설정](db-migration/postgres-init-config.md)

[pgagent 설정](db-migration/pgagent-config.md)

[pgagent 포트 설정](db-migration/pgagent-config.md)

[Dump 파일 생성](db-migration/Dump-file-create.md)

DB 모두 생성한 후 각 계정별 기본 스키마 설정

kisti_bbp_db=# ALTER ROLE bbpapp SET search_path = bio, stdm, public;
ALTER ROLE
kisti_bbp_db=# ALTER ROLE bbpsvc SET search_path = bio, stdm, public;
ALTER ROLE
kisti_bbp_db=# ALTER ROLE bbpown SET search_path = pgagent, public;

setsid nohup /app/jdk-17.0.16/bin/java -jar -Dspring.profiles.active=test -Dserver.address=192.168.130.86 -Dserver.port=9000 ./bbp-manager.jar > /logs/manager/manager.log 2>&1 < /dev/null &

[DB 현행화 작업](db-migration.md)