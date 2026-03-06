# 설치하기

---

## 설치 usb 만들기

- Rocky linux 공식홈페이지에서 iso 파일 다운로드
    - [https://rockylinux.org/ko/download](https://rockylinux.org/ko/download)
    - 처음에 boot 로 다운 받았는데 설치하는 과정에서 인식을 못함(minimal 혹은 dvd 다운로드 해야 설치 가능한 듯)
- rufus 프로그램 다운로드
    - [https://rufus.ie/ko/](https://rufus.ie/ko/)
- 설치 참고 문서
    - [https://cherrue.github.io/linux/infra/Windows-PC에-RL8-설치/](https://cherrue.github.io/linux/infra/Windows-PC%EC%97%90-RL8-%EC%84%A4%EC%B9%98/)

## 필수 패키지 설치

```
$ yum install -y net-tools unzip wget curl tar bzip2 gzip gcc gcc-c++
```

## ssh 설정

```
$ sudo vi /etc/ssh/sshd_config

#Port 22 -> 주석 풀고 원하는 값으로 변경
```

## 포트 열기

```
# semanage 사용에 필요한 패키지 확인
$ yum provides /usr/sbin/semanage
마지막 메타자료 만료확인 1 day, 12:46:18 이전인: 2021년 12월 12일 (일) 오후 01시 39분 45초.
policycoreutils-python-utils-2.9-16.el8.noarch : SELinux policy core python
                                               : utilities
리포지토리      : @System
일치하는 항목 :
파일 이름 : /usr/sbin/semanage
```

- 위에서 확인한 policycoreutils-python-utils 패키지 다운로드

```
$ sudo yum install policycoreutils-python-utils
$ semanage -h
usage: semanage [-h]                {import,export,login,user,port,ibpkey,ibendport,interface,module,node,fcontext,boolean,permissive,dontaudit}
                ...

semanage is used to configure certain elements of SELinux policy with-out
requiring modification to or recompilation from policy source.

$ sudo semanage port -a -t ssh_port_t -p tcp 252
$ netstat -tnlp
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
tcp        0      0 0.0.0.0:252             0.0.0.0:*               LISTEN      -
tcp6       0      0 :::252                  :::*                    LISTEN      -

# firewalld, sshd 재기동
$ systemctl restart sshd
$ systemctl restart firewalld
```

## 설치완료

![image.png](../../../../../../ai-learning/ai-advanced-course/week4-notes/image.png)