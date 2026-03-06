# DMZ

| 번호 | 영역 | 업무명 | 호스트명 | SW 정보 |  |  |  |  |  |  |  |  |  | 설치 담당 | 구성 담당 | 비고 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | 구분 | SW명 | 버전 | 계정 | 그룹 | 설치경로 | 로그경로 | 환경파일 | 사용port | 사용port 용도 |  |  |  |
| 1 | DMZ | 사용자포털 WEB #1 | buwb001 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf |  |  | 펜타시스템 | 솔리데오 |  |
| 2 | DMZ | 사용자포털 WEB #2 | buwb002 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf |  |  | 펜타시스템 | 솔리데오 |  |
| 3 | DMZ | 메일서버 | bmls001 | 기타 | Postfix | 3.5.8 | postfix | postfix | /app/postfix | /logs/postfix | /etc/postfix/main.cf |  |  | 펜타시스템 | 솔리데오 |  |
|  |  |  |  | 기타 | fluentBit | 1.9.1 | fluent | postfix | /app/fluent-bit | /logs/fluent-bit | /etc/fluent-bit/fluent-bit.conf |  |  | 펜타시스템 | 솔리데오 |  |
|  |  |  |  | 기타 | ElasticSearch | 7.9 | elasticsearch | elasticsearch | /app/elasticsearch | /logs/elasticsearch | /app/elasticsearch/conf/elasticsearch.yml |  |  | 펜타시스템 | 솔리데오 |  |
| 4 | DMZ | 배포중계 | bdps001 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf |  |  | 펜타시스템 | 솔리데오 |  |
|  |  |  |  | SDK | OpenJDK | 17.0.16 | kistibbp | was | /app/jdk-17.0.16 |  |  |  |  | 펜타시스템 | 솔리데오 |  |
| 5 | DMZ | NTP/DNS(외부) | bend001 | 기타 | Chronyd | 4.5 | root | root | /usr/sbin | /var/log/chrony | /etc/chrony/chrony.conf |  |  | 펜타시스템 | 펜타시스템 | NTP |
|  |  |  |  | 기타 | Bind | 9.11.36 | root | root | /usr/sbin | /var/log/named | /etc/named.conf |  |  | 펜타시스템 | 펜타시스템 | DNS |
| 6 | DMZ | Repo/참조유전체 중계 | brps001 | WEB | Nginx | 1.28.0 | nginx | was | /app/nginx | /logs/nginx | /etc/nginx/nginx.conf |  |  | 펜타시스템 | 인실리코젠 |  |
