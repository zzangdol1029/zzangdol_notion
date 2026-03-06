# 시스템 재기동

1. 공통 검증 서버
- nexus 재기동 → su - nginx sudo ./nginx
- redmine 재기동 →
- jenkins 재기동 → sudo systemctl start jenkins
- redis 기동 → sudo systemctl restart redis
- gitlab 재기동 → sudo gitlab-ctl start
- code, gateway, file, eureka 재기동 → jenkins 빌드를 통해서 기동
1. 공통 WEB/WAS 서버
- 사용자, 관리, 연구, GIMS 포털 → jenkins 빌드를 통해서 기동
1. DB 서버
- postgresql → pg_ctl -D /data/postgresql start
- postgresql → sudo systemctl status pgagent_17.service