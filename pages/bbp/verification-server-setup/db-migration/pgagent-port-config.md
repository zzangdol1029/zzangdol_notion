# pgagent 포트 설정

pgAgent용 systemd 서비스 파일 확인: 

/usr/lib/systemd/system/pgagent_17.service

### pgAgent가 실행되지 않는 문제

- `pgagent_17.service` 실행 시 상태가 `Active: inactive (dead)`
- `ps -ef | grep pgagent` 에서 프로세스 없음
- PostgreSQL 실제 포트 → **15432**
- `pgagent_17.conf` 의 `DBPORT` 값 → **5432**

포트 불일치로 pgAgent가 DB 연결 실패 → 즉시 종료됨

**pgAgent는 PostgreSQL와 동일한 포트로 연결되어야 정상 실행**

---

### 원인 확인

1. **postgreSQL 포트 확인**
    
    `netstat -ntlp | grep postgres` 
    
    tcp   0  0 0.0.0.0:15432   0.0.0.0:*  LISTEN  195988/postgres
    

1. **systemd 서비스 파일에서 ExecStart 확인**
    
    `cat /usr/lib/systemd/system/pgagent_17.service`
    
    ExecStart=/usr/bin/pgagent_17 -s ${LOGFILE} hostaddr=${DBHOST} dbname=${DBNAME} user=${DBUSER} port=${DBPORT}
    EnvironmentFile=/etc/pgagent/pgagent_17.conf   # ← 이런 식의 줄이 있음
    
    - `ExecStart` 에 `port=${DBPORT}` 로 되어 있어서 실제 포트 값은 **EnvironmentFile** 안에서 결정됨.
    - EnvironmentFile → `/etc/pgagent/pgagent_17.conf` 확인

---

### pgAgent 포트 수정

1. **DBPORT 값 확인 및 수정** 
    
    `vi /etc/pgagent/pgagent_17.conf`
    
    DBPORT=15432
    

1. **systemd 환경 설정 재적용**
    
    `systemctl daemon-reload`
    
    systemd가 변경된 설정 파일(EnvironmentFile)을 다시 읽도록 하는 작업
    

1. **서비스 재시작**
    
    `systemctl restart pgagent_17.service`
    

1. **실행 상태 확인** 
    
    `systemctl status pgagent_17.service`
    
    프로세스 목록에서 확인: 
    
    `ps -ef | grep pgagent`
    

1. **자동시작 설정**
    
    `systemctl enable pgagent_17.service` 
    
    확인: `systemctl is-enabled pgagent_17.service`
    

---