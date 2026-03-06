# 서버 시간 동기화

- 서버 설치 중 로그 시간이 이상해서 확인해보니 시간 동기화가 안되어있어서 그랬던 것이었다.
- 기존 리눅스 설치 중 timezone을 선택해주었기 때문에 문제가 없는 줄 알았으나 주기적으로 동기화 하지 않으면 엇나가는 것 같다.

```bash

# 현재 상태 확인
$ timedatectl status
               Local time: Thu 2024-09-19 07:17:40 KST
           Universal time: Wed 2024-09-18 22:17:40 UTC
                 RTC time: Thu 2024-09-19 07:17:40
                Time zone: Asia/Seoul (KST, +0900)
System clock synchronized: no
              NTP service: n/a
          RTC in local TZ: yes

# ntp 서버와 동기화 해줄 chrony 패키지를 설치해준다.
$ yum install chrony -y

# 아래 명령어를 이용해 ntp 서버를 이용한 시간 동기화가 가능하다.
$ timedatectl set-ntp true

# 서비스 등록 및 시작
$ systemctl enable chronyd
$ systemctl start chronyd

```

- 설정완료

```
$ timedatectl status
               Local time: Thu 2024-09-19 16:28:57 KST
           Universal time: Thu 2024-09-19 07:28:57 UTC
                 RTC time: Thu 2024-09-19 16:28:57
                Time zone: Asia/Seoul (KST, +0900)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: yes
```