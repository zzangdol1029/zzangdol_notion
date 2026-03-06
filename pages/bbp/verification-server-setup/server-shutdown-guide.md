# 서비스별 서버 종료 가이드 (Server Shutdown Guide)

> **실행 순서:** 7번부터 WEB → WAS → 나머지 → DB

---

## 1. Jenkins (젠킨스)

젠킨스는 보안 설정 때문에 웹 주소창 입력보다는 POST 요청이나 시스템 명령어를 권장합니다.

- **안전한 종료 (POST 요청):** ❌ 안 됨

```bash
curl -X POST http://[서버IP]:8080/safeExit
```

- **서비스 중지 (Systemd):** 실행은 `start`

```bash
systemctl stop jenkins
systemctl status jenkins
systemctl start jenkins
```

---

## 2. GitLab (깃랩)

깃랩은 내부 서비스가 많아 전용 관리 도구를 사용하는 것이 가장 깔끔합니다.

- **표준 종료:** 실행은 `start`

```bash
gitlab-ctl stop
gitlab-ctl start
```

- **감시 프로세스(runsvdir) 포함 강제 종료**

이미지에서 확인된 감시자 PID(30382)를 먼저 죽여야 자식 프로세스가 다시 살아나지 않습니다.

```bash
kill -9 30382
pkill -f gitlab
# 이거 잘 안됨.
```

---

## 3. Redis (레디스)

포트 번호에 따라 접속 정보를 명시해야 할 때가 있습니다.

- **기본 포트(6379) 종료:**

```bash
redis-cli shutdown
```

- **특정 포트(9105) 종료:**

```bash
redis-cli -p 9105 shutdown
```

- **레디스 서버 종료:**

```bash
pkill redis-server
```

- **프로세스 ID(PID)로 직접 종료:** (특정 포트 종료가 안 될 경우)

```bash
kill -9 해당pid
```

- **레디스 실행:**

```bash
# 참고: connection refused 할 때, cli에 들어와 있을 수 있다.
# not connected > 이런 식으로 되어 있을 수 있다. 여기서 나와서 실행해야 한다.
# redis.conf가 있는 경로에서 예) /etc/redis.conf
redis-server ./redis.conf --port 9105 &
# & 을 붙여 백그라운드에서 실행

redis-cli -p 9105

# ping을 보냈을 때 pong 오면 성공
ping

# 확인은 다시 cli에서 나와서
ss -tulnp | grep 9105
```

---

## 4. Nexus (넥서스)

넥서스 설치 경로의 bin 디렉토리에서 실행합니다.

- **표준 종료:**

```bash
./nexus stop
```

- **표준 실행:**

```bash
./nexus start
```

- **실행 확인:**

```bash
ss -tulnp | grep 8081
```

---

## 5. Redmine (레드마인 / Ruby 서버)

레드마인은 보통 루비 기반 서버(Puma 등)로 실행되므로 관련 프로세스를 찾아 종료합니다.

- **프로세스 확인:**

```bash
ps -ef | grep ruby
ss -lnpt | grep :3000
```

- **종료:**

```bash
kill -15 [PID]
```

---

## 6. Tomcat / Java 관련

- **스크립트 종료:**

```bash
./shutdown.sh
```

- **여러 자바 프로세스 일괄 종료:**

```bash
kill -15 [PID1] [PID2] [PID3] ...
```

---

## 7. Nginx (엔진엑스)

- **안전하게 끄기:**

```bash
# 엔진엑스 경로의 sbin 진입
./nginx -s quit
```

- **실행:**

```bash
# 시작
./nginx

# 확인
ps -ef | grep nginx
```
