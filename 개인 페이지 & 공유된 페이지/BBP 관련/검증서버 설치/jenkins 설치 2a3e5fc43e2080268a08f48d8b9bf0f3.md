# jenkins 설치

계정 : jenkins

설치 위치 : /app/jenkins

---

Jenkins 설치

1. 폴더에 파일 업로드
    
    -rw-r--r--. 1 root root 95330812 11월 6 13:06 jenkins-2.528.1-1.1.noarch.rpm
    -rw-r--r--. 1 root root 3175 11월 6 13:06 jenkins.io-2023.key
    -rw-r--r--. 1 root root 85 11월 6 13:06 jenkins.repo
    
    -rw-r--r--. 1 root    root      189964 11월  6 14:19 tzdata-java-2025b-1.el8.noarch.rpm
    

1. 설치
    
    `dnf install ./*.rpm --disablerepo=*`
    
    - --disablerepo=* : 외부 저장소 접근 차단

1. 서비스 시작 및 확인
    
    `systemctl start jenkins`
    
    `systemctl enable jenkins`
    
    `systemctl status jenkins`
    

1. 방화벽 설정 (포트 8080)
    
    `firewall-cmd --add-port=8080/tcp --permanent`
    
    `firewall-cmd --reload`
    
    `firewall-cmd --list-ports`
    

1. 웹 점검
    
    `ss -tulnp | grep 8080`
    
    `curl -v http://192.168.0.75:8080`
    

- 설치 확인

`rpm -qa | grep jenkins`

`rpm -ql jenkins-2.528.1-1.1.noarch`

/usr/bin/jenkins
/usr/lib/systemd/system/jenkins.service
/usr/lib/tmpfiles.d/jenkins.conf
/usr/share/java/jenkins.war
/usr/share/jenkins/migrate
/var/cache/jenkins
/var/lib/jenkins

/var/lib/jenkins : Jenkins 홈 디렉터리

/usr/share/java/jenkins.war : 실행 파일 본체

/usr/lib/systemd/system/jenkins.service : 서비스 설정 파일

- visudo로 새 규칙 파일 열기

/etc/sudoers.d/ 디렉터리에 새 파일을 만듭니다.

`visudo /etc/sudoers.d/jenkins-systemctl`

# jenkins 사용자가 비밀번호 없이 Jenkins 서비스를 제어하도록 허용

jenkins ALL=(root) NOPASSWD: /usr/bin/systemctl status jenkins, /usr/bin/systemctl restart jenkins, /usr/bin/systemctl stop jenkins, /usr/bin/systemctl start jenkins

jenkins exeshell에서 실행할 권한 부여