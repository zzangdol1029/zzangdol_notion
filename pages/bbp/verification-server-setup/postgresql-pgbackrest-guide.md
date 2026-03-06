# PGresetBACK

**Sophluster**님, KISTI 바이오 빅데이터 플랫폼의 안정적인 운영을 위한 **PostgreSQL 17 & pgBackRest 운영 가이드**를 정리해 드립니다. 이 문서는 팀장님의 기술 자산이자, 추후 팀원들과 공유할 수 있는 표준 매뉴얼이 될 것입니다.

---

# [운영 가이드] PostgreSQL 17 백업 및 복구 체계 구축 보고서

**작성일:** 2026-02-27

**환경:** Rocky Linux 8, PostgreSQL 17, pgBackRest v2.58.0

---

## 1. 시스템 환경 및 주요 경로

서버 내 주요 설정 및 데이터 경로는 다음과 같이 구성되었습니다.

| **항목** | **경로 / 설정값** | **비고** |
| --- | --- | --- |
| **OS / DB** | Rocky Linux 8 / PostgreSQL 17 | 서비스명: `postgresql-17` |
| **Data Directory** | `/var/lib/pgsql/17/data` | DB 물리 데이터 저장소 |
| **Config 파일** | `/var/lib/pgsql/17/data/postgresql.conf` | 메인 설정 파일 |
| **Custom Config** | `/var/lib/pgsql/17/data/postgresql_bbp.conf` | KISTI BBP 전용 설정 (Port 15432 등) |
| **Log Directory** | `/home/postgres/log` | CSV 형식 로그 저장소 |
| **Backup 저장소** | `/var/lib/pgbackrest` | pgBackRest 아카이브 및 백업본 |
| **Backup 설정** | `/etc/pgbackrest.conf` | pgBackRest 실행 환경 설정 |

---

## 2. 데이터베이스 설정 (postgresql_bbp.conf)

기본 설정 외에 백업 및 운영 효율을 위해 적용된 핵심 파라미터입니다.

- **접속 설정:** Port `15432`, `max_connections = 300`
- **아카이브 모드:**
  - `archive_mode = on`
  - `archive_command = 'pgbackrest --stanza=main archive-push %p'`
  - `wal_level = replica` (백업 및 복구의 필수 요건)
- **특이사항:** `pg_stat_statements`, `pg_hint_plan` 라이브러리 프리로드 적용

---

## 3. pgBackRest 설정 (pgbackrest.conf)

백업 엔진이 DB에 접속하고 데이터를 저장하기 위한 설정입니다.

```ini
[main]
pg1-path=/var/lib/pgsql/17/data
pg1-port=15432
pg1-socket-path=/run/postgresql

[global]
repo1-path=/var/lib/pgbackrest
repo1-retention-full=2   # 전체 백업본 2개 유지 (초과 시 자동 삭제)
process-max=4            # 병렬 처리 수
log-level-console=info
```

> **참고:** `pgbackrest.conf`에서 값 뒤에 주석(`# ...`)을 달면 설정 오류(`[032]`)가 발생하므로, 주석은 반드시 윗줄에 작성합니다. (본 예시는 가독성을 위해 인라인 주석을 남겼으나, 운영 시에는 윗줄 주석으로 옮기는 것을 권장합니다.)

---

## 4. 주요 운영 명령어 (CLI)

### A. 백업 수행

```bash
# 백업 상태 및 목록 확인
sudo -u postgres pgbackrest info

# 전체 백업(Full) 수동 실행
sudo -u postgres pgbackrest --stanza=main --type=full backup
```

### B. 특정 시점 복구 (PITR)

최근 수행한 20:05:00 복구 성공 사례를 기반으로 한 절차입니다.

```bash
# 1. DB 서비스 중지
sudo systemctl stop postgresql-17

# 2. 복구 실행 (Delta 모드 사용으로 속도 최적화)
sudo -u postgres pgbackrest --stanza=main \
  --type=time \
  --target="2026-02-27 20:05:00" \
  --delta restore

# 3. DB 서비스 시작
sudo systemctl start postgresql-17

# 4. 쓰기 모드 전환 (psql 접속 후 실행)
# SELECT pg_wal_replay_resume();
```

---

## 5. 자동화 설정 (Crontab)

백업의 지속성을 위해 `postgres` 계정에 등록된 스케줄입니다.

- **진입:** `sudo -u postgres crontab -e`
- **설정 내용:** (사용자 요구에 맞게 조정 가능)
  - 매일 새벽 특정 시간대 차등(diff) 백업 및 주간 전체(full) 백업 권장.

---

## 6. 장애 대응 및 주의사항

1. **설정 파일 주석 주의:** `pgbackrest.conf`에서 값 뒤에 주석(`# ...`)을 달면 설정 오류(`[032]`)가 발생하므로 주석은 반드시 윗줄에 작성합니다.
2. **권한 관리:** 모든 설정 파일과 데이터 디렉토리는 `postgres:postgres` 소유여야 하며, `600` 또는 `640` 권한을 유지해야 합니다.
3. **복구 가능 지점:** PITR 복구는 **최초의 전체 백업 완료 시점 이후**부터 가능합니다.
