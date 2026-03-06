# ElasticSearch, FluentBit

소유자: WANSOO KIM
최종 편집 일시: 2025년 7월 28일 오후 1:06

1. 개발서버 23번 ElasticSearch : 7.9.3
2. 개발서버 54번 Fluent-Bit(td-agent-bit)   : 1.9.1

rocky os는 fluent-bit 최신 버전이 1.9.1임 해당 버전에서 보내는 _type을 es 8대에서는 받지 못해서 7.9버전으로 다운그레이드 진행

es : 설정파일 elasticsearch.yml  (ssl 적용 시 추가설정이 필요함) (9200 방화벽 허용 필요)

     [node.name](http://node.name/): node-1 

     network.host: 192.168.0.23(설치서버 IP)

     xpack.security.enabled: false → ssl 설정 후 추후 추가설정이 필요함

     systemctl restart elasticsearch

 

fluent-bit : /etc/td-agent-bit 해당 경로의 parsers.conf, td-agent-bit.conf
parsers.conf 파일의 마지막 설정으로 parsing

[PARSER]
Name    extract_json
Format  regex
Regex   ^.*?: (?<log_json>{.*})$
Time_Key access_time
Time_Format %Y-%m-%dT%H:%M:%S.%L%z
Time_Keep   On
Decode_Field_AS json log_json

td-agent-bit.conf 파일

flush 5

daemon Off

log_level  debug(운영 시 info)

log_file     /var/log/td-agent-bit/td-agent-bit.log (로그파일 경로)

마지막 input, output 설정

[INPUT]
name tail
tag  gateway.log
path /home/kistibbp/app/back-end/logs/gateway.log
parser extract_json
db   /var/log/flb-gateway.db
refresh_interval 5

[OUTPUT]
Name  es
Match gateway.*
Host  192.168.0.23
Port  9200
Index gateway-log
Logstash_Format Off
Retry_limit false
HTTP_User elastic
HTTP_Passwd Cloud12#$

fluent-bit 설치

1.

wget [https://packages.fluentbit.io/centos/8/x86_64/td-agent-bit-1.9.10-1.x86_64.rpm](https://packages.fluentbit.io/centos/8/x86_64/td-agent-bit-1.9.10-1.x86_64.rpm)

sudo rpm -ivh td-agent-bit-1.9.10-1.x86_64.rpm

sudo systemctl start td-agent-bit

/usr/bin/td-agent-bit --version

elasticsearch 설치

1.

wget [https://artifacts.elastic.co/downloads/elasticsearch/elasticsearch-7.9.3-x86_64.rpm](https://artifacts.elastic.co/downloads/elasticsearch/elasticsearch-7.9.3-x86_64.rpm)

sudo rpm -ivh elasticsearch-7.9.3-x86_64.rpm

sudo systemctl start elasticsearch

curl [http://localhost:9200](http://localhost:9200/)

- `xpack.security.enabled: true` 설정 시,
- `xpack.security.transport.ssl.enabled: true` **반드시 추가 필요**