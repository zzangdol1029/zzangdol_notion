# 설치

[https://nginx.org/en/linux_packages.html#RHEL](https://nginx.org/en/linux_packages.html#RHEL)

---

```
# 필수요소 설치
$ sudo yum install yum-utils

# yum repository 추가 (아래 내용 복붙 후 저장)
$ vi /etc/yum.repos.d/nginx.repo

```

[nginx-stable]
name=nginx stable repo
baseurl=http://nginx.org/packages/centos/$releasever/$basearch/
gpgcheck=1
enabled=1
gpgkey=https://nginx.org/keys/nginx_signing.key
module_hotfixes=true

[nginx-mainline]
name=nginx mainline repo
baseurl=http://nginx.org/packages/mainline/centos/$releasever/$basearch/
gpgcheck=1
enabled=0
gpgkey=https://nginx.org/keys/nginx_signing.key
module_hotfixes=true

```
# mainline 버전 선택을 위한 명령어 입력 후 install

$ sudo yum-config-manager --enable nginx-mainline
$ sudo yum install nginx
```

---

# 방화벽 설정(80번 포트 허용)

```
$ firewall-cmd --permanent --zone=public --add-port=80/tcp
$ firewall-cmd --reload
```

# 설치 완료

![image.png](../../../../../../ai-learning/ai-advanced-course/week4-notes/image.png)