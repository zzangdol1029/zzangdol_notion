# 설치하기

[https://wiki.crowncloud.net/?How_to_Install_GitLab_on_RockyLinux_8](https://wiki.crowncloud.net/?How_to_Install_GitLab_on_RockyLinux_8)

## 1. 필요한 패키지 다운로드

```
$ yum -y install curl vim policycoreutils python3-policycoreutils git
```

## 2. gitlab repository 추가

```
$ vim /etc/yum.repos.d/gitlab_gitlab-ce.repo

###############################
[gitlab_gitlab-ce]
name=gitlab_gitlab-ce
baseurl=https://packages.gitlab.com/gitlab/gitlab-ce/el/8/$basearch
repo_gpgcheck=1
gpgcheck=1
enabled=1
gpgkey=https://packages.gitlab.com/gitlab/gitlab-ce/gpgkey
       https://packages.gitlab.com/gitlab/gitlab-ce/gpgkey/gitlab-gitlab-ce-3D645A26AB9FBD22.pub.gpg
sslverify=1
sslcacert=/etc/pki/tls/certs/ca-bundle.crt
metadata_expire=300

[gitlab_gitlab-ce-source]
name=gitlab_gitlab-ce-source
baseurl=https://packages.gitlab.com/gitlab/gitlab-ce/el/8/SRPMS
repo_gpgcheck=1
gpgcheck=1
enabled=1
gpgkey=https://packages.gitlab.com/gitlab/gitlab-ce/gpgkey
       https://packages.gitlab.com/gitlab/gitlab-ce/gpgkey/gitlab-gitlab-ce-3D645A26AB9FBD22.pub.gpg
sslverify=1
sslcacert=/etc/pki/tls/certs/ca-bundle.crt
metadata_expire=300
##################################

```

## 3. gitlab 설치

```
$ yum install gitlab-ce -y

Transaction Summary
==================================================================================================================================================
Install  118 Packages

Total download size: 1.1 G
Installed size: 2.4 G
Downloading Packages:
.
.
It looks like GitLab has not been configured yet; skipping the upgrade script.

       *.                  *.
      ***                 ***
     *****               *****
    .******             *******
    ********            ********
   ,,,,,,,,,***********,,,,,,,,,
  ,,,,,,,,,,,*********,,,,,,,,,,,
  .,,,,,,,,,,,*******,,,,,,,,,,,,
      ,,,,,,,,,*****,,,,,,,,,.
         ,,,,,,,****,,,,,,
            .,,,***,,,,
                ,*,.

     _______ __  __          __
    / ____(_) /_/ /   ____ _/ /_
   / / __/ / __/ /   / __ `/ __ \
  / /_/ / / /_/ /___/ /_/ / /_/ /
  \____/_/\__/_____/\__,_/_.___/

Thank you for installing GitLab!
```

## 4. 설정

```
# 외부에서 접근하는 url과 gitlab 자체 웹서버(puma) 설정 변경

$ vi /etc/gitlab/gitlab.rb

## GitLab configuration settings
##! This file is generated during initial installation and **is not** modified
##! during upgrades.

...

external_url 'http://192.168.184.60:8082'

...

################################################################################
## GitLab Puma
##! Tweak puma settings.
##! Docs: https://docs.gitlab.com/ee/administration/operations/puma.html
################################################################################

...

puma['worker_processes'] = 0

...

### Advanced settings
puma['port'] = 8083

...
```

## 5. 방화벽 오픈

```
$ firewall-cmd --permanent --zone=public --add-port=8082/tcp
$ firewall-cmd --permanent --zone=public --add-port=8083/tcp
$ firewall-cmd --reload
```

## 6. 접속 및 프로젝트 push 완료

- 관리자 계정 정보
    
    kistibbp / Tkdghkck!0104
    

![image.png](../../../../../../ai-learning/ai-advanced-course/week4-notes/image.png)