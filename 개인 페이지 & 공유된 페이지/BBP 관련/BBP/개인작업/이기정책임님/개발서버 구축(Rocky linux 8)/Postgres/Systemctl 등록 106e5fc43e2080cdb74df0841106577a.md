# Systemctl 등록

- 최초 설치시 소스코드를 이용한 설치를 했기 때문에 systemctl에 서비스 등록이 안되어 있어서 서버 전원을 껐다가 키면 pg_ctl 을 이용해서 디비서버를 켜주어야 한다.
- 위 작업이 귀찮기 때문에 systemctl에 새로운 서비스로 등록을 해서 컴퓨터 부팅 시 daemon이 서비스를 자동으로 실행하도록 등록하자.

```bash
$ vi /usr/lib/systemd/system/postgres.service

[Unit]
Description=PostgreSQL server
After=network.target

[Service]
Type=forking

User=postgres
Group=postgres

Environment=PGSTARTTIMEOUT=270
Environment=PGDATA=/home/postgres/postgresql_data
Environment=PGLOG=/home/postgres/postgreSQL16/log/postgresql.log

ExecStart=/home/postgres/postgreSQL16/bin/pg_ctl start -l ${PGLOG} -D ${PGDATA} -s
ExecStop=/home/postgres/postgreSQL16/bin/pg_ctl stop -D ${PGDATA} -s
ExecReload=/home/postgres/postgreSQL16/bin/pg_ctl reload -D ${PGDATA} -s

TimeoutSec=300

[Install]
WantedBy=multi-user.target

$ systemctl enable postgres
$ systemctl start postgres
```

- 위와 같이 진행하면 systemctl을 이용해서 pg_ctl을 실행할 때 root 로 실행하는 꼴이 되어서 실행이 안된다. SElinux 때문인데 일단 임시방편으로 SElinux의 실행 모드를 변경하는 방법으로 해결하였다

```bash
$ sestatus
SELinux status:                 enabled
SELinuxfs mount:                /sys/fs/selinux
SELinux root directory:         /etc/selinux
Loaded policy name:             targeted
Current mode:                   enforcing
Mode from config file:          enforcing
Policy MLS status:              enabled
Policy deny_unknown status:     allowed
Memory protection checking:     actual (secure)
Max kernel policy version:      33

$ setenforce 0

$ sestatus
...
Current mode:                   permissive
...
```