# Dump 파일 생성

pg_dump -Fc -Z9 --exclude-extension=pgagent --exclude-extension=postgis --exclude-extension=timescaledb --exclude-extension=pg_stat_statements -f /home/postgres/backups/dump-$(date +%Y%m%d%H%M).backup kistibbpd