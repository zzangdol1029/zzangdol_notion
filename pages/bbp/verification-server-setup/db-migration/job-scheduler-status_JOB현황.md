# JOB현황

| JOB명 | 목적 | 시점 | STEP | 역할 | KIND | 코드 |
| --- | --- | --- | --- | --- | --- | --- |
| JOB_QUERY_LOG_FILE_DELETE | QUERY로그 파일 제거 | 매일 02:00 |  | '/home/postgres/log' 에 ''postgresql-%Y-%m-%d'' 파일에 대한 자동 정리(14일 이후 삭제) | Batch | # 14일 지난 CSV 삭제 cd / && find /home/postgres/log -name 'postgresql-*.csv' -mtime +14 -delete # 날짜형 작은 로그(<=1KB) 즉시 삭제 cd / && find /home/postgres/log -name 'postgresql-????-??-??' -size -1024c -delete |
| Nightly DB Backup | DB(kistibbpd) 백업 | 매일 02:00 |  |  | Batch | /home/postgres/backups/pg_backup.sh |
| Optimize_Schema_Analyze | 통계 갱신용 (매일 새벽) | 매일 03:00 |  | 통계 갱신 | SQL | call stdm.pr_optimize_schema('bio', 'ANALYZE'); |
| Terminate Aborted Sessions | idle in transaction (aborted) session에 대한 정리 | 5분 마다 |  | 10분 이상 된 pid 종료 처리 | SQL | SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE state IN ('idle in transaction (aborted)', 'idle in transaction')   AND now() - state_change > interval '10 minutes'   AND datname = current_database()   AND pid <> pg_backend_pid()   AND backend_type = 'client backend'   AND application_name <> 'pgAgent'; |
| Optimize_Schema_Vaccum | 공간 회수 포함 | 일요일 04:00 |  | 공간 회수 및 통계 갱신 | SQL | call stdm.pr_optimize_schema('bio', 'VACUUM'); |
| LOG_PARTITION_MAINT | 테이블 파티션 자동생성 및 삭제 | 매일 23:30 |  | 로그_원천 팩트 (월별 파티션 루트) 생성 : 다음달 분 생성 삭제 : 파티션 테이블 : 3개월치 보관 말일 7일 전 ~ 말일까지 23:30 에 실행 | SQL | CALL stdm.pr_log_partition_maint(3, 7); |
| JOB_QUERY_LOG_SNAPSHOT | /home/postgres/log' 에 ''postgresql-%Y-%m-%d'' 파일에 대한 DB SNAPSHOT 및 데시보드용 일 집계JOB | 매일 00:10 | 1 | /home/postgres/log' 에 ''postgresql-%Y-%m-%d'' 로 수집된 QUERY LOG 파일을 읽어 저장 | SQL | CALL stdm.pr_log_ingest_csvlog_day(current_date - 1); |
|  |  |  | 2 | 데시보드용 QEURY 실행 실적 일 집계 | SQL | CALL stdm.pr_log_refresh_perf_stmt_daily(current_date - 1); |
| bbp_stdm_user_sync | bbp -> stdm 간 사용자 동기화 | 1분 마다 |  | 사용자정보 수신용 I/F (포털-->메타) | SQL | call stdm.pr_tms_tbl_user_if('admin'); |
| DB_DATA_INCREASE_SNAPSHOT | 테이블 데이터 증가량 수집을 위한 정기 스냅샷 수집 | 매일 00:00 |  | 데이터 증가량 수집을 위한 정기 스냅샷 |  | CALL stdm.pr_tms_tbl_sz_snapshot_l(); |
