# 설치 (1)

- 참고문서: [https://www.atlantic.net/dedicated-server-hosting/how-to-install-sonatype-nexus-repository-manager-on-oracle-linux-8/](https://www.atlantic.net/dedicated-server-hosting/how-to-install-sonatype-nexus-repository-manager-on-oracle-linux-8/)
- 계정정보
    
    kistibbp / kistibbp!0104
    

```bash
# Systemctl 등록하는 부분이 문서와 다름 -> step3는 아래 작성한 내용으로 수행
$ vi /usr/lib/systemd/system/nexus.service

[Unit]
Description=nexus service
After=network.target

[Service]
Type=forking
LimitNOFILE=65536
User=nexus
Group=nexus
ExecStart=/home/nexus/app/nexus/bin/nexus start
ExecStop=/home/nexus/app/nexus/bin/nexus stop
Restart=on-abort

[Install]
WantedBy=multi-user.target

$ systemctl daemon-reload
$ systemctl start nexus
$ systemctl enable nexus
```