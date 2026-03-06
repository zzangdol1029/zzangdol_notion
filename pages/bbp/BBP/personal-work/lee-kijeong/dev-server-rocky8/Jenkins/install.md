# 설치

[https://www.jenkins.io/doc/book/installing/linux/#red-hat-centos](https://www.jenkins.io/doc/book/installing/linux/#red-hat-centos)

- 계정정보
    
    kistibbp / kistibbp!0104
    

## **Long Term Support release로 설치**

- 설치 과정 중에 java 17 함께 설치함.

```
$ sudo wget -O /etc/yum.repos.d/jenkins.repo \
    https://pkg.jenkins.io/redhat-stable/jenkins.repo
$ sudo rpm --import https://pkg.jenkins.io/redhat-stable/jenkins.io-2023.key
$ sudo yum upgrade
# Add required dependencies for the jenkins package
$ sudo yum install fontconfig java-17-openjdk
$ sudo yum install jenkins
$ sudo systemctl daemon-reload
```

## systemctl에 등록 및 jenkins 시작

```
$ sudo systemctl enable jenkins
$ sudo systemctl start jenkins
```

## 방화벽 포트 추가(jenkin 기본 포트: 8080)

```

$ firewall-cmd --permanent --zone=public --add-port=8080/tcp
```

# 설치완료

![image.png](../../../../../../ai-learning/ai-advanced-course/week4-notes/image.png)