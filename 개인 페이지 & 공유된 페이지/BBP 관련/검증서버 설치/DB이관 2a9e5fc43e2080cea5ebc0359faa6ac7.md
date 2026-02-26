# DB이관

[0000_1. 신규DB서버초기환경설정.txt](DB%EC%9D%B4%EA%B4%80/0000_1._%EC%8B%A0%EA%B7%9CDB%EC%84%9C%EB%B2%84%EC%B4%88%EA%B8%B0%ED%99%98%EA%B2%BD%EC%84%A4%EC%A0%95.txt)

[0000_2.PostgreSQL 신규 서버 초기 설정 단계별 체크리스트.txt](DB%EC%9D%B4%EA%B4%80/0000_2.PostgreSQL_%EC%8B%A0%EA%B7%9C_%EC%84%9C%EB%B2%84_%EC%B4%88%EA%B8%B0_%EC%84%A4%EC%A0%95_%EB%8B%A8%EA%B3%84%EB%B3%84_%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8.txt)

[0000_3.systemd_service_guide.txt](DB%EC%9D%B4%EA%B4%80/0000_3.systemd_service_guide.txt)

[0001_postgresql.conf_정리.txt](DB%EC%9D%B4%EA%B4%80/0001_postgresql.conf_%EC%A0%95%EB%A6%AC.txt)

[0002_postgresql_bbp.conf_커스텀 설정 운영 매뉴얼.txt](DB%EC%9D%B4%EA%B4%80/0002_postgresql_bbp.conf_%EC%BB%A4%EC%8A%A4%ED%85%80_%EC%84%A4%EC%A0%95_%EC%9A%B4%EC%98%81_%EB%A7%A4%EB%89%B4%EC%96%BC.txt)

[0003_Extension_Package설치.txt](DB%EC%9D%B4%EA%B4%80/0003_Extension_Package%EC%84%A4%EC%B9%98.txt)

[0005_PostgreSQL_pgAgent 운영 관련 파일 정리.txt](DB%EC%9D%B4%EA%B4%80/0005_PostgreSQL_pgAgent_%EC%9A%B4%EC%98%81_%EA%B4%80%EB%A0%A8_%ED%8C%8C%EC%9D%BC_%EC%A0%95%EB%A6%AC.txt)

[0010_서버 로컬 ssh 접속, systemd, pgagent, connection 상태 등.txt](DB%EC%9D%B4%EA%B4%80/0010_%EC%84%9C%EB%B2%84_%EB%A1%9C%EC%BB%AC_ssh_%EC%A0%91%EC%86%8D_systemd_pgagent_connection_%EC%83%81%ED%83%9C_%EB%93%B1.txt)

[0020_bio_schema_migrate_runbook.txt](DB%EC%9D%B4%EA%B4%80/0020_bio_schema_migrate_runbook.txt)

[0030_PostgreSQL DB Migration Manual.txt](DB%EC%9D%B4%EA%B4%80/0030_PostgreSQL_DB_Migration_Manual.txt)

[0110_postgresql_migration_manual_full_detailed.txt](DB%EC%9D%B4%EA%B4%80/0110_postgresql_migration_manual_full_detailed.txt)

[0120_postgresql_migration_manual_full_detailed.docx](DB%EC%9D%B4%EA%B4%80/0120_postgresql_migration_manual_full_detailed.docx)

[0130_postgresql_migration_manual_full_detailed.html](DB%EC%9D%B4%EA%B4%80/0130_postgresql_migration_manual_full_detailed.html)

[default_privileges_bbpapp.sql](DB%EC%9D%B4%EA%B4%80/default_privileges_bbpapp.sql)

[잡스케쥴러현황.xlsx](DB%EC%9D%B4%EA%B4%80/%EC%9E%A1%EC%8A%A4%EC%BC%80%EC%A5%B4%EB%9F%AC%ED%98%84%ED%99%A9.xlsx)

[설정](DB%EC%9D%B4%EA%B4%80/%EC%84%A4%EC%A0%95%202a9e5fc43e208015a71ec141bee4e2d4.md)

192.168.130.85

15432 : kisti_bbp_db

bbpapp / bbpapp12#$

bbpown / bbpown12#$

[postgres DB 초기 설정](DB%EC%9D%B4%EA%B4%80/postgres%20DB%20%EC%B4%88%EA%B8%B0%20%EC%84%A4%EC%A0%95%202abe5fc43e20808abf6dd98a5d002d05.md)

[pgagent 설정](DB%EC%9D%B4%EA%B4%80/pgagent%20%EC%84%A4%EC%A0%95%202abe5fc43e2080e49772f2692e7b3d65.md)

[pgagent 포트 설정](DB%EC%9D%B4%EA%B4%80/pgagent%20%ED%8F%AC%ED%8A%B8%20%EC%84%A4%EC%A0%95%202abe5fc43e20802da5b8fcf462a45b74.md)

[Dump 파일 생성](DB%EC%9D%B4%EA%B4%80/Dump%20%ED%8C%8C%EC%9D%BC%20%EC%83%9D%EC%84%B1%202b1e5fc43e2080a18f19e3e469a2e93d.md)

DB 모두 생성한 후 각 계정별 기본 스키마 설정

kisti_bbp_db=# ALTER ROLE bbpapp SET search_path = bio, stdm, public;
ALTER ROLE
kisti_bbp_db=# ALTER ROLE bbpsvc SET search_path = bio, stdm, public;
ALTER ROLE
kisti_bbp_db=# ALTER ROLE bbpown SET search_path = pgagent, public;

setsid nohup /app/jdk-17.0.16/bin/java -jar -Dspring.profiles.active=test -Dserver.address=192.168.130.86 -Dserver.port=9000 ./bbp-manager.jar > /logs/manager/manager.log 2>&1 < /dev/null &

[DB 현행화 작업](DB%EC%9D%B4%EA%B4%80/DB%20%ED%98%84%ED%96%89%ED%99%94%20%EC%9E%91%EC%97%85%202c5e5fc43e2080a49b03c1afc0708a18.md)