# Ubuntu OS 설치

1. 우분투 이미지 파일 생섬 및 설치
2. ip4 설정 : ip4 설정 manual 설정으로 입력

ssh 설치

1. sudo su - root
2. apt update
3. apt install openssh-server
4. systemctl status ssh
5. vi /etc/ssh/sshd_config

 - Port 252

1. 방화벽 설정

  - ufw allow 252/tcp

  - systemctl restart ssh