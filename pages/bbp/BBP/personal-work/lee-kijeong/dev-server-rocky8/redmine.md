# redmine

## 1. 루비 설치

- 레드마인은 루비로 만들어진 어플리케이션임 → 루비 설치 필요
- 참고 문서: [https://computingforgeeks.com/install-ruby-on-rhel-centos-rocky-linux/](https://computingforgeeks.com/install-ruby-on-rhel-centos-rocky-linux/)

```bash
# 루비 설치 중 psych에서 include 해올 yamlh이 없다는 에러가 남
# => libyaml-devel 패키지가 필요한데 yum에서는 없음 -> dnf 이용
$ dnf install epel-release -y
$ dnf config-manager --set-enabled powertools
$ dnf install -y libyaml-devel
```

## 2. 레드마인 설치

- 참고 문서: [https://jhproject.tistory.com/159](https://jhproject.tistory.com/159)

```bash
## root 계정
# 참고문서의 4번 진행 중 bundle install하면 redcarpet 에러남
$ yum install ruby-devel
# postgres 루비 라이브러리 다운로드
$ yum install postgresql-devel

## redmine 계정
$ env ARCHFLAGS="-arch x86_64" gem install pg
$ gem install pg  --   --with-pg-lib=/usr/lib

```

## 3. 테스트 서버 실행

```bash
# webrick gem이 없어서 에러가 남
$ vi /home/redmine/redmine-5.1.3/Gemfile
# 파일에 아래 문구 추가
gem 'webrick'

$ bundle install

$ rails server -u webrick -e production
```

<aside>
💡

테스트 서버로도 동접자 20명 정도는 충분히 수용 가능하다고 함: 테스트 서버로 실행하는 것에 무리는 없을 것이라 판단되나 이후 문제가 된다면 Nginx 등에 Passenger 이용해서 띄우는게 좋다고 함.

</aside>

## 4. Systemctl 등록

```bash
# daemon이 실행할 sh 작성
$ vi /home/redmine/redmine-daemon.sh

#### redmine-daemon.sh 내용 ######
#!/bin/bash
cd /home/redmine/redmine-5.1.3
bundle exec rails server -u webrick -e production
##################################
```

![image.png](redmine/image.png)

```bash
# root 계정으로 수행
$ vi /usr/lib/systemd/system/redmine.service

[Unit]
Description=Redmine server

[Service]
Type=simple

User=redmine
Group=redmine

ExecStart=sh /home/redmine/redmine-daemon.sh
#Restart=on-failure

[Install]
WantedBy=multi-user.target

$ systemctl start redmine
$ systemctl status redmine
● redmine.service - Redmine server
   Loaded: loaded (/usr/lib/systemd/system/redmine.service; disabled; vendor preset: disabled)
   Active: active (running) since Fri 2024-09-20 10:41:15 KST; 2min 15s ago
 Main PID: 7628 (sh)
    Tasks: 4 (limit: 100167)
   Memory: 165.7M
   CGroup: /system.slice/redmine.service
           ├─7628 /usr/bin/sh /home/redmine/redmine-daemon.sh
           └─7629 /usr/bin/ruby bin/rails server -u webrick -e production

Sep 20 10:41:15 kistidev systemd[1]: Started Redmine server.
Sep 20 10:41:16 kistidev sh[7629]: => Booting WEBrick
Sep 20 10:41:16 kistidev sh[7629]: => Rails 6.1.7.8 application starting in production http://0.0.0.0:3000
Sep 20 10:41:16 kistidev sh[7629]: => Run `bin/rails server --help` for more startup options
Sep 20 10:41:17 kistidev sh[7629]: [2024-09-20 10:41:17] INFO  WEBrick 1.8.1
Sep 20 10:41:17 kistidev sh[7629]: [2024-09-20 10:41:17] INFO  ruby 3.1.5 (2024-04-23) [x86_64-linux]
Sep 20 10:41:17 kistidev sh[7629]: [2024-09-20 10:41:17] INFO  WEBrick::HTTPServer#start: pid=7629 port=3000
Sep 20 10:41:31 kistidev sh[7629]: 192.168.184.58 - - [20/Sep/2024:10:41:31 KST] "GET / HTTP/1.1" 200 5045
Sep 20 10:41:31 kistidev sh[7629]: - -> /

$ systemctl enable redmine
```