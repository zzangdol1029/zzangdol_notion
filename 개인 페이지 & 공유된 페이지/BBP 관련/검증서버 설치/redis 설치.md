# redis 설치

### redis 설치

1. **폴더에 파일 업로드**
    
    -rw-r--r--. 1 root  root    948196 11월  6 15:00 redis-5.0.3-5.module_el8.4.0+2583+b9845322.x86_64.rpm
    

1. **설치**
    
    `dnf install ./redis-*.rpm --disablerepo=*`
    

1. **서비스 시작 및 확인**
    
    `systemctl start redis`
    
    `systemctl enable redis`
    
    `systemctl status redis`
    

- 포트 확인
    
     `netstat -ntlp | grep redis`
    

tcp        0      0 127.0.0.1:6379          0.0.0.0:*               LISTEN      57871/redis-server

기본포트: 6379

1. **설정 파일 수정 (포트 변경)**
    
    `vi /etc/redis.conf`
    

# 기존

port 6379

# 변경

port 9105

1. **(필요 시) 방화벽 설정 (새 포트 허용)**
    
    확인: `firewall-cmd --list-ports`
    
    포트 열기: 
    
    `firewall-cmd --add-port=9105/tcp --permanent`
    
    `firewall-cmd --reload`
    

1. **(필요 시) SELinux 포트 등록**
    
    기존 등록 확인: `semanage port -l | grep redis`
    
    9105 같은 비표준 포트를 사용한다면 등록 필요: 
    
    `semanage port -a -t redis_port_t -p tcp 9105`
    
    Redis가 포트 변경 후 정상 실행되더라도 비표준 포트를 사용한다면 SELinux 포트 라벨 등록 필요 (실행은 됐는데 외부 접근, 바인딩, 자동시작, 보안 설정 변경 같은 상황에서 뒤늦게 걸리는 경우가 있음)
    

1. **재시작 및 포트 적용 확인**
    
    `systemctl restart redis`
    

`netstat -ntlp | grep redis`

tcp        0      0 127.0.0.1:9105          0.0.0.0:*               LISTEN      59809/redis-server

1. **동작 확인**
    
    `redis-cli -p 9105 ping` # PONG
    

1. **로그 확인**
    
    /etc/redis.conf 파일 안에서 logfile 항목 확인
    
    logfile /var/log/redis/redis.log(로그파일 지정된 경우): `tail -f /var/log/redis/redis.log`
    
    logfile “”(로그파일 사용하지 않는 경우):  `journalctl -u redis -n 50` (systemd가 관리하는 서비스 로그)
    

---

### 설치 정보

- **실행 파일 위치:** /usr/bin/redis-server
- **설정 파일 위치:** /etc/redis.conf
- **로그:** /var/log/redis/redis.log

- **redis-server** → Redis DB 서버 실행 파일
- **redis-cli** → Redis 서버 접속 도구
- 서비스 파일(systemd) - systemctl start/stop 할 때 읽는 서비스 유닛 파일: /usr/lib/systemd/system/redis.service

---

### redis 계정 설정

- **로그인 설정**
    
    su - redis 
    This account is currently not available.
    
    `cat /etc/passwd`: redis:x:988:985:Redis server:/var/lib/redis:/sbin/nologin → 로그인 불가
    
    `sudo usermod -s /bin/bash redis`
    

- **비밀번호 설정**
    
    `sudo grep '^redis' /etc/shadow`
    
    redis:!!:20403:0:99999:7::: → 비밀번호가 “전혀 없는 상태”이고 동시에 “잠금(locked)” 상태
    
    비밀번호 설정: `sudo passwd redis`
    

---

### redis 계정 전용 권한 부여

redis 계정이 redis 서비스만 start/stop/restart 가능하도록 설정

sudoers.d 파일 생성

파일 경로: /etc/sudoers.d

user-sudo 파일에 내용 추가

redis ALL=(root) NOPASSWD: /usr/bin/systemctl status redis, /usr/bin/systemctl restart redis, /usr/bin/systemctl stop redis, /usr/bin/systemctl start redis

확인: `sudo -l -U redis`

redis 설정

vi /etc/redis.conf 

- bind 0.0.0.0 ##전체접속가능하도록 설정 추후 요청하는 ap서버에서 접속 가능하도록 변경
- requirepass redis12#$ ##레디스 접속 시 비밀번호

sudo systemctl restart redis

netstat -nlp |grep redis