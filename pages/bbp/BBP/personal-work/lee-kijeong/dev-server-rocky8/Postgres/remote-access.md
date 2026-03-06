# 원격접속

- 최초 서버 설치시에는 로컬에서만 접근이 가능하도록 설정되어 있다.
- 원격에서 접근 가능하도록 하기 위해서는 postgres의 설정 파일을 수정 하고 방화벽을 열어야 한다.

## 1. postgresql.conf 설정 파일 수정

```
$ vi /home/postgres/postgresql_data/postgresql.conf

# 열린 파일에서 listen_addresses 주석을 해제하고 *로 바꾸어준다.

# -----------------------------
# PostgreSQL configuration file
# -----------------------------
#

...

#------------------------------------------------------------------------------
# CONNECTIONS AND AUTHENTICATION
#------------------------------------------------------------------------------

# - Connection Settings -

# listen_addresses = 'localhost'          # what IP address(es) to listen on;

...
```

![image.png](remote-access/26cc6be9-3645-4754-817a-45717070ac57.png)

## 2. pg_hba.conf 설정 파일 수정

```
$ vi /home/postgres/postgresql_data/pg_hba.conf

# 열린 파일에서 address 부분을 변경해준다.

# PostgreSQL Client Authentication Configuration File
# ===================================================
#

...

# ----------------------------------
# Put your actual configuration here
# ----------------------------------
#
# If you want to allow non-local connections, you need to add more
# "host" records.  In that case you will also need to make PostgreSQL
# listen on a non-local interface via the listen_addresses
# configuration parameter, or via the -i or -h command line switches.

# CAUTION: Configuring the system for local "trust" authentication
# allows any local user to connect as any PostgreSQL user, including
# the database superuser.  If you do not trust all your local users,
# use another authentication method.

# TYPE  DATABASE        USER            ADDRESS                 METHOD

# "local" is for Unix domain socket connections only
local   all             all                                     trust
# IPv4 local connections:
host    all             all             127.0.0.1/32            trust
# IPv6 local connections:
host    all             all             ::1/128                 trust

...
```

![image.png](../../../../../../ai-learning/ai-advanced-course/week4-notes/image.png)

## 3. 방화벽 해제 및 postgres server reload

```
$ firewall-cmd --permanent --zone=public --add-port=5432/tcp
$ firewall-cmd --reload

$ pg_ctl reload -l /home/postgres/postgreSQL16/log/postgresql.log -D /home/postgres/postgresql_data
```

## 4. 클라이언트에서 접속 테스트

![image.png](../../../../../../ai-learning/ai-advanced-course/week2-notes/Linear%20Regression/image%201.png)