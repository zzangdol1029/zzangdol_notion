# 설치(소스파일 다운로드 이용)

https://www.postgresql.org/docs/16/installation.html

[http://www.koreaoug.org/dbms/12987](http://www.koreaoug.org/dbms/12987)

## 1. 그룹 및 유저 생성

```
$ groupadd postgres
$ useradd -d /home/postgres -g postgres -m postgres

$ su postgres
```

## **2. PostgreSQL 설치 파일 압축 풀기**

```
$ wget https://ftp.postgresql.org/pub/source/v16.4/postgresql-16.4.tar.bz2
$ tar xvf postgresql-16.4.tar.gz
$ mkdir ./postgreSQL16
```

## 3. configure 실행

```
## !중요! 여기부터 /home/postgres/postgreSQL16 위치에서 수행
$ cd /home/postgres/postgreSQL16
$ /home/postgres/postgresql-16.4/configure --prefix=/home/postgres/postgreSQL16 --without-icu --without-readline
```

## 4. 빌드 수행

```
$ make world
$ make check
$ make install-world
```

## **6. 설치 후 필요한 몇 가지 설정**

```
$ vi /home/postgres/.bash_profile

# 마지막 줄에 아래 내용 복붙 후 저장
export LD_LIBRARY_PATH=/home/postgres/postgreSQL16/bin
export PATH=/home/postgres/postgreSQL16/bin:$PATH
export MANPATH=/home/postgres/postgreSQL16/share/man:$MANPATH
```

## **7. 초기 DB 생성**

```
$ pwd
/home/postgres
$ mkdir postgresql_data
$ mkdir /home/postgres/postgreSQL16/log
$ which initdb
~/postgreSQL16/bin/initdb
$ initdb -D /home/postgres/postgresql_data
```

## **8. 서버 기동 및 로그 확인**

```
$ pg_ctl start -l /home/postgres/postgreSQL16/log/postgresql.log -D /home/postgres/postgresql_data
waiting for server to start.... done
server started
```

## 9. psql로 접속

```
$ psql
postgres=# 
```

# 설치 완료

![image.png](install-from-source/26d6a6d2-022e-4428-9b91-fd0044c1e706.png)/26d6a6d2-022e-4428-9b91-fd0044c1e706.png)