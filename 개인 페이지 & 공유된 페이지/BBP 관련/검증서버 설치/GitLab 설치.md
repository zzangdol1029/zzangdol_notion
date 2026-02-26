# GitLab 설치

## 오프라인 서버 환경 구축 및 설치

압축 파일을 오프라인 서버로 옮긴 후, 의존성을 먼저 설치하고 GitLab을 설치합니다.

### 1. 의존성 패키지 설치

오프라인 서버의 압축 해제된 디렉토리로 이동하여 의존성 패키지를 먼저 설치합니다.

- **RHEL/CentOS 계열 (`rpm`):**Bash
    
    `cd /path/gitlab_deps
    sudo rpm -ivh *.rpm`
    
    (이 과정에서 의존성 문제가 발생하면, 누락된 `.rpm` 파일을 다시 온라인에서 다운로드해야 합니다.)
    
- **Debian/Ubuntu 계열 (`dpkg`):**Bash
    
    `cd /path/gitlab_deps
    # `--force-depends`는 사용하지 않는 것이 좋으나, 문제 발생 시 고려
    sudo dpkg -i *.deb
    # 누락된 의존성을 시스템이 인지하게 함
    sudo apt-get -f install`
    

### 2. GitLab Omnibus 패키지 설치

의존성 설치가 완료된 후, GitLab Omnibus 패키지를 설치합니다.

- **RHEL/CentOS 계열:**Bash
    
    `sudo rpm -ivh gitlab-ce-*.rpm`
    
- **Debian/Ubuntu 계열:**Bash
    
    `sudo dpkg -i gitlab-ce-*.deb`
    

### 3. 초기 설정 및 재설정

설치 후 GitLab의 초기 설정을 시작하고 서비스를 시작합니다.

1. **초기 설정 파일 수정:**`/etc/gitlab/gitlab.rb` 파일을 열어 `external_url`을 오프라인 서버에서 접근할 수 있는 도메인 또는 IP 주소로 설정합니다.Ruby
    
    `external_url 'http://192.168.1.100'`
    
2. **설정 적용 및 시작:**`gitlab-ctl reconfigure` 명령을 실행하여 Nginx, PostgreSQL, Redis 등 모든 GitLab 구성 요소를 설정하고 시작합니다.Bash
    
    `sudo gitlab-ctl reconfigure`
    
3. **서비스 확인:**`sudo gitlab-ctl status` 명령으로 모든 서비스가 정상적으로 실행되는지 확인합니다. 웹 브라우저로 설정한 `external_url`에 접속하여 GitLab 초기 화면이 뜨는지 확인합니다.

---

GitLab 설치

1. gitlab 폴더에 파일 업로드
- rw-r--r--. 1 root root 1047896 11월 6 12:25 ca-certificates-2025.2.80_v9.0.304-80.2.el8_10.noarch.rpm
-rw-r--r--. 1 root root 361948 11월 6 12:25 curl-7.61.1-34.el8_10.8.x86_64.rpm
-rw-r--r--. 1 root root 311252 11월 6 12:25 libcurl-7.61.1-34.el8_10.8.x86_64.rpm
-rw-r--r--. 1 root root 96956 11월 6 12:25 openssh-askpass-8.0p1-26.el8_10.x86_64.rpm
-rw-r--r--. 1 root root 537484 11월 6 12:25 openssh-8.0p1-26.el8_10.x86_64.rpm
-rw-r--r--. 1 root root 661096 11월 6 12:25 openssh-clients-8.0p1-26.el8_10.x86_64.rpm
-rw-r--r--. 1 root root 506052 11월 6 12:25 openssh-server-8.0p1-26.el8_10.x86_64.rpm
-rw-r--r--. 1 root root 1492628984 11월 6 12:25 gitlab-ce-18.5.1-ce.0.el8.x86_64.rpm
1. sudo rpm -Uvh /home/git/ca-certificates-*.rpm \

> /home/git/curl-*.rpm \\
         /home/git/libcurl-*.rpm
> 
1. sudo rpm -Uvh /home/git/openssh-*.rpm
2. sudo rpm -Uvh /home/git/gitlab-ce-*.rpm

GitLab 서비스 점검

1. 설정 적용 : /etc/gitlab/gitlab.rb 변경
- 파일 백업
- external_url '[http://192.168.0.75:8082](http://192.168.0.75:8082/)'
- nginx['listen_addresses'] = ['0.0.0.0']
- nginx['listen_port'] = 8082
- puma['port'] = 8083
- 위의 내용 파일에 입력 후 저장
1. sudo gitlab-ctl reconfigure 
- 해당 명령어를 통해서 gitlab 설정 저장 및 psql, web, git 등 설치 및 설정
- sudo netstat -tuln | grep 8082 명령어도 네트워크 확인(tcp        0      0 0.0.0.0:8082            0.0.0.0:*               LISTEN)
1. sudo gitlab-ctl status 
- 해당 명령어를 통해서 gitlab 프로세스 확인
- 방화벽 허용 : sudo firewall-cmd --permanent --add-port=8082/tcp
- ip:8082로 웹 점검
- sudo cat /etc/gitlab/initial_root_password 파일에서 root 패스워드 확인

참고 : gitlab 전체 재기동 명령어 sudo gitlab-ctl restart

생성 계정

gitlab-www:x:975:974::/var/opt/gitlab/nginx:/bin/false
git:x:974:973::/var/opt/gitlab:/bin/sh
gitlab-redis:x:973:972::/var/opt/gitlab/redis:/bin/false
gitlab-psql:x:972:971::/var/opt/gitlab/postgresql:/bin/sh
gitlab-prometheus:x:971:970::/var/opt/gitlab/prometheus:/bin/sh

git 계정으로 gitlab-ctl 실행 허용

매우 조심히

sudo visudo /etc/sudoers.d/

@includedir /etc/sudoers.d

sudo visudo /etc/sudoers.d/gitlab-git-control

git ALL=(root) NOPASSWD: /opt/gitlab/bin/gitlab-ctl status, /opt/gitlab/bin/gitlab-ctl restart, /opt/gitlab/bin/gitlab-ctl stop, /opt/gitlab/bin/gitlab-ctl start

git 계정으로 접속

sudo gitlab-ctl status 로 확인

zzangdol / Cloud12#$

[GitLab 계정 등록](GitLab%20%EC%84%A4%EC%B9%98/GitLab%20%EA%B3%84%EC%A0%95%20%EB%93%B1%EB%A1%9D.md)