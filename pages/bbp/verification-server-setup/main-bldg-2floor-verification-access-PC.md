# 본관 2층 검증 접속 PC

1. 공통 작업 내역 진행사항 확인 -> 반입 반출을 2월 1까지? 공통 기능 관련 내용은 2월 5일까지
2. 본관 2층 검증영역 개발 셋팅 파일 준비 및 1번 자리 ssh 접속 불가 현상 관련 작업 스케쥴 정리 -> 1) pc 변경하여 테스트, ssh -vvv -p 22 [root@192.168.130.86](mailto:root@192.168.130.86) 으로 접속 테스트
3. 물리 계층 및 네트워크 환경 확인 (랜선 교체 포함)
사용자께서 언급하신 랜선 교체는 아주 좋은 접근입니다.

랜선 및 포트 스왑:

결과 A: 랜선을 바꿨더니 잘 안되던 PC가 잘 된다 → 기존 랜선 불량 혹은 스위치 허브의 특정 포트 불량.

결과 B: 랜선을 바꿔도 여전히 그 PC만 안 된다 → PC 자체의 소프트웨어 설정 혹은 서버에서 해당 IP(.32)에 대한 차단 가능성.

IP 충돌 확인: 안 되는 PC의 전원을 끄고, 다른 장치에서 해당 IP(.32)로 ping을 날려보세요. 응답이 온다면 사내 다른 장비와 IP가 중복된 상태입니다.

1. SSH 상세 로그 확인 (가장 확실한 방법)
SSH 접속 시 -vvv 옵션을 주면 접속 과정을 아주 상세하게 볼 수 있습니다. 어느 단계에서 멈추는지 확인하는 것이 핵심입니다.

Bash

ssh -vvv root@***.***.***.***
어디서 멈추나요?

Expectating SSH2_MSG_KEXINIT: 암호화 알고리즘 협상 중 멈춘다면 MTU(Maximum Transmission Unit) 값 문제일 확률이 높습니다.

Entering interactive session: 세션 진입 직후 멈춘다면 서버의 환경 변수나 로드 파일(~/.bashrc 등) 문제일 수 있습니다.

1. 주요 원인 추측 및 해결 방안
① MTU(최대 전송 단위) 불일치
웹 서핑은 작은 패킷 위주로 흐르기도 해서 괜찮지만, SSH는 인증 과정에서 큰 패킷을 보낼 때가 있습니다. 이때 경로상에 이 패킷을 처리하지 못하는 장비가 있으면 '입력 창 이후 멈춤' 현상이 발생합니다.

테스트: 안 되는 PC에서 MTU 값을 강제로 낮춰서 접속해 봅니다. (예: 1400 이하로 설정)

② 서버 측의 접근 제한 (/etc/hosts.deny 등)
서버에서 특정 IP 대역이나 특정 IP에 대해 접근을 제한했을 수 있습니다.

확인: 서버에 접속 가능한 PC에서 아래 파일들을 확인해 보세요.

/etc/hosts.allow 및 /etc/hosts.deny

iptables -L 혹은 ufw status (방화벽 설정)

/etc/ssh/sshd_config 내의 AllowUsers 혹은 Match 구문

③ DNS 역조회 (DNS Reverse Lookup) 지연
서버가 접속하려는 PC의 IP를 도메인으로 변환하려고 시도하다가 응답이 늦어지면 타임아웃이 발생하거나 멈춘 것처럼 보일 수 있습니다.

해결: 서버의 /etc/ssh/sshd_config 파일에서 UseDNS no로 설정되어 있는지 확인해 보세요.

④ ARP 캐시 오류
공유기나 스위치에 이전 장비의 MAC 주소 정보가 남아 있어 패킷이 꼬이는 경우입니다.

해결: PC의 네트워크 어댑터를 '사용 안 함' 했다가 다시 '사용'으로 변경하거나, ARP 테이블을 초기화합니다.

추천하는 점검 순서
-vvv 옵션으로 접속: 로그의 마지막 줄이 무엇인지 확인합니다.

랜선 및 포트 교체: 물리적 결함 여부를 빠르게 배제합니다.

서버 로그 확인: 정상 접속되는 PC로 서버에 들어가서 /var/log/auth.log (Ubuntu/Debian) 또는 /var/log/secure (CentOS/RHEL) 파일을 실시간으로 띄워놓고(tail -f), 안 되는 PC로 접속을 시도해 보세요. 서버가 왜 거절하는지 혹은 왜 응답을 안 주는지 기록이 남습니다.

먼저 ssh -vvv 명령어를 입력했을 때 멈추는 구간의 마지막 메시지를 알려주시면 더 구체적인 해결책을 찾아드릴 수 있습니다.
-> 설치 진행
3. 검증영역 시연용 DB 구성을 위한 작업 준비

시연용 SCHEMA bio_demo 스키마 생성해 놓음

1. 개발 DB에서 bio shema dump
2. 개발 DB의 테이블, 컬럼만 dump
3. 검증 DB에 bio_YYMMDD schema 생성
4. bio_demo와 bio_YYMMDD 구조 비교
-- 두 DB(스키마) 간의 테이블 및 컬럼 구성 차이 확인 (PostgreSQL 예시)
SELECT
COALESCE(a.table_name, b.table_name) AS table_name,
COALESCE(a.column_name, b.column_name) AS column_name,
a.data_type AS db_a_type,
b.data_type AS db_b_type,
CASE
WHEN a.column_name IS NULL THEN 'B에만 존재'
WHEN b.column_name IS NULL THEN 'A에만 존재'
WHEN a.data_type <> b.data_type THEN '데이터 타입 불일치'
ELSE '동일'
END AS status
FROM (
SELECT table_name, column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'public' -- 비교하려는 스키마 A
) a
FULL OUTER JOIN (
SELECT table_name, column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'test_schema' -- 비교하려는 스키마 B
) b ON a.table_name = b.table_name AND a.column_name = b.column_name
WHERE a.column_name IS NULL OR b.column_name IS NULL OR a.data_type <> b.data_type;
5. 검증 시연 DB로 덤프 떠놓은 insert 쿼리를 바탕으로 데이터 insert