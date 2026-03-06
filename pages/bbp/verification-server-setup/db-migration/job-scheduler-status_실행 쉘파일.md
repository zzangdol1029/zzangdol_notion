# 실행 쉘파일

| 파일명 | 위치_속성 | 내용 |
| --- | --- | --- |
| pg_backup.sh | -rwxr-x--- 1 postgres postgres 1275  9월 24 15:23 /home/postgres/backups/pg_backup.sh | #------------------------------------------------------------------ |
|  |  | # 목적 : postgresql 의 pgagent 에서 DB Backup를 하기위한 sh 파일 |
|  |  | # 위치 : /home/postgres/backups/pg_backup.sh |
|  |  | # 권한 부여 |
|  |  | # chmod 750 /home/postgres/backups/pg_backup.sh |
|  |  | # chown postgres:postgres /home/postgres/backups/pg_backup.sh |
|  |  | #------------------------------------------------------------------ |
|  |  | #!/bin/bash |
|  |  | set -euo pipefail |
|  |  | # 시작 디렉터리 고정(cd / or cd /home/postgres) |
|  |  | cd / |
|  |  | TS=$(date +%Y%m%d%H%M) |
|  |  | OUT=/home/postgres/backups/dump-kistibbpd-$TS.backup |
|  |  | TMP=${OUT}.tmp |
|  |  | LOG=/home/postgres/backups/pg_backup_kistibbpd.log |
|  |  | echo "[$(date -Iseconds)] [INFO] START backup -> $OUT" >> "$LOG" |
|  |  | /usr/pgsql-17/bin/pg_dump -h /run/postgresql -p 15432 -d kistibbpd -Fc -Z9 -f "$TMP" |
|  |  | # 무결성 검증: 파일 전체 읽힘 (스키마만 출력, /dev/null 버림) |
|  |  | if /usr/pgsql-17/bin/pg_restore -s -f /dev/null "$TMP" >/dev/null 2>&1; then |
|  |  | mv "$TMP" "$OUT" |
|  |  | BYTES=$(stat -c%s "$OUT") |
|  |  | echo "[$(date -Iseconds)] [OK] DONE size=${BYTES}B file=$OUT" >> "$LOG" |
|  |  | else |
|  |  | echo "[$(date -Iseconds)] [FAIL] VERIFY failed: $TMP" >> "$LOG" |
|  |  | rm -f "$TMP" |
|  |  | exit 1 |
|  |  | fi |
|  |  | # 7일 이상 된 파일 삭제 |
|  |  | find /home/postgres/backups -type f -name "dump-kistibbpd-*.backup" -mtime +6 -delete |
