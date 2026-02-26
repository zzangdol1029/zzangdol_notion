# pgagent 설정

vi /usr/lib/systemd/system/pgagent_17.service → 그대로

vim /etc/pgagent/pgagent_17.conf

DBNAME=kistibbpd
DBUSER=bbpown

PGPASSWORD=bbpown12#$
DBHOST=127.0.0.1
DBPORT=15432
LOGFILE=/var/log/pgagent_17.log

 vim /var/log/pgagent_17.log

systemctl daemon-reload

systemctl restart pgagent_17.service

systemctl status pgagent_17.service

psql -v ON_ERROR_STOP=1 -d kistibbpd -p 15432 -f /usr/share/pgagent_17-4.2.3/pgagent.sql

CREATE TABLE IF NOT EXISTS public.pgagent_test (last_run timestamptz);

`DO $$DECLARE    v_jobid integer;    v_jobclid integer;BEGIN    -- 1. 테스트용 테이블 생성    CREATE TABLE IF NOT EXISTS public.pgagent_test (last_run timestamptz);    -- 2. Job Class ID 가져오기    SELECT jclid INTO v_jobclid FROM pgagent.pga_jobclass LIMIT 1;    IF NOT FOUND THEN        RAISE EXCEPTION 'pgagent.pga_jobclass 테이블에 데이터가 없습니다.';    END IF;    -- 3. 기본 Job 생성    INSERT INTO pgagent.pga_job (jobjclid, jobname, jobenabled)    VALUES (v_jobclid, 'my_test_job_v4', true)    RETURNING jobid INTO v_jobid;    -- 4. Job Step 생성 (jstconnstr에 전체 연결 문자열을 지정)    INSERT INTO pgagent.pga_jobstep (jstjobid, jstname, jstenabled, jstkind, jstcode, jstconnstr, jstonerror)    VALUES (        v_jobid,        'step_1_insert_time',        true,        's', -- SQL 스크립트        'INSERT INTO public.pgagent_test VALUES (now());',        'hostaddr=127.0.0.1 port=15432 dbname=kistibbpd user=bbpown', -- << 수정된 부분        'f' -- on error: fail    );    -- 5. 스케줄 생성 (1회 즉시 실행)    INSERT INTO pgagent.pga_schedule (jscjobid, jscname, jscenabled, jscstart)    VALUES (v_jobid, 'run_now_schedule', true, *now*());END $$;`

—조회되면 정상

SELECT * FROM public.pgagent_test;

cd /etc/systemd/system

### ① pgagent 계정을 dba 그룹에 추가

`pgagent`가 `dba` 그룹의 권한을 가질 수 있도록 추가합니다.

Bash

`sudo usermod -aG dba pgagent`

### ② 백업 폴더 및 스크립트 권한 조정

`dba` 그룹이 해당 폴더와 파일을 제어할 수 있게 합니다.

Bash

`# 폴더 소유 그룹 변경 및 권한 부여 (쓰기 가능하게)
sudo chgrp -R dba /data/db_backup/
sudo chmod -R 775 /data/db_backup/

# 스크립트 실행 권한 확인
sudo chmod +x /data/db_backup/pg_backup.sh`

### 3. 서비스 재시작

그룹 추가 등의 설정이 적용되려면 서비스를 반드시 재시작해야 합니다.

Bash

`sudo systemctl restart pgagent_17`

### 방법 A: `pgagent` 계정에 실행 권한 부여 (가장 추천)

`pgagent` 계정을 `dba` 그룹에 넣으셨다면, 해당 실행 파일의 그룹 권한을 조정하여 해결할 수 있습니다.

Bash

`# 1. postgresql 설치 경로의 그룹을 dba로 변경 (이미 되어있다면 통과)
sudo chgrp dba /app/postgresql/bin/pg_dump

# 2. 그룹 사용자에게 실행 권한(x) 부여
sudo chmod 755 /app/postgresql/bin/pg_dump

# 3. (중요) 상위 폴더들에도 접근 권한(x)이 있어야 합니다.
sudo chmod +x /app /app/postgresql /app/postgresql/bin`

sudo -u pgagent /app/postgresql/bin/pg_dump --version