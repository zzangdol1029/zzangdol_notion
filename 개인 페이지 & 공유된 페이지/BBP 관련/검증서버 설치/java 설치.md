# java 설치

1. 3개 파일 업로드
- rw-r--r--. 1 root root 511288 11월 6 10:54 java-17-openjdk-17.0.17.0.10-1.el8.x86_64.rpm
-rw-r--r--. 1 root root 5370384 11월 6 10:54 java-17-openjdk-devel-17.0.17.0.10-1.el8.x86_64.rpm
-rw-r--r--. 1 root root 48521192 11월 6 10:54 java-17-openjdk-headless-17.0.17.0.10-1.el8.x86_64.rpm
1. 아래 명령어를 통해 java 설치

sudo rpm -ivh --nodeps  \
java-17-openjdk-17.0.17.0.10-1.el8.x86_64.rpm \
java-17-openjdk-devel-17.0.17.0.10-1.el8.x86_64.rpm \
java-17-openjdk-headless-17.0.17.0.10-1.el8.x86_64.rpm

1. java -version 으로 설치 여부 확인
2. 의존성라이브러리가 설치되지 않아 문제가 발생될 수 있음