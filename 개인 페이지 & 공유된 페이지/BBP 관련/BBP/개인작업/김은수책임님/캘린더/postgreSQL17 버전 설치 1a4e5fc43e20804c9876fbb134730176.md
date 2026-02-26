# postgreSQL17 버전 설치

날짜: 2025년 2월 24일

window power shell[관리자 권한 실행]

```bash
winget install PostgreSQL.PostgreSQL —version 17.04
```

기존에 16버전을 사용하고 있었고 17을 다운받은 이력이 있었나봄… 그래서 아래와 같은 오류메세지가 뜸 

해당 메세지가 뜬 이윤 winget 명령어를 실행하는데 postgreSQL 17패키지가 여러개 감지되었기 때문임 (17과 중국어버전에서 혼란스러운 winget…)

## 입력 조건과 일치하는 패키지가 여러 개 있습니다. 입력을 구체화하십시오.
이름                   장치 ID                  원본

PostgreSQL中文手册 9NBLGGH4NSM4             msstore
PostgreSQL 17      PostgreSQL.PostgreSQL.17 winget

```bash
winget install --id PostgreSQL.PostgreSQL —version 17
```

—id 옵션을 이용하여 정확한 패키지id를 선택합니다.

그리고 16을 지우는데 … 16지우고 17설치하는것을 권장한다는데…. 반대로 함 ㅜㅜ

```bash
winget uninstall --id PostgreSQL.PostgreSQL.16
```

삭제가 잘 되고 제어판에도 16지워지고 17이 생성되어 있음

설치된 버전을 psql 쉘에서 이용하려 하는데 비번을 입력하라고함…(17버전이 비번 입력없이 설치되었고 16버전에 설정한 비번도 틀리다고 한다….)

```bash
psql: 오류: "localhost" (::1), 5433 포트로 서버 접속 할 수 없음: 치명적오류:  사용자 "postgres"의 password 인증을 실패했습니다
계속하려면 아무 키나 누르십시오 . . .
```

일단 두개지 문제를 해결하라고 함

1. 비번 설정
2. 5433아니면 5432 둘중에 어떤 포트에서 작동하는지 확인 

난 비번 설정한적없으니

Get-Service | Where-Object { $_.Name -like "*postgresql*" }

실행 결과 →  표형식 그려서 나옴

netstat -ano | findstr LISTEN | findstr :543

→ 포트번호에 돌아가는 거 ? 나옴 (수정)

notepad "C:\Program Files\PostgreSQL\17\data\postgresql.conf”

메모장으로 설정파일 열어서 

host    all             all             127.0.0.1/32            trust

trust⇒ 비번없이 postgres를 사용하는 설정을 바꾸고

ALTER USER postgres WITH PASSWORD '새로운비밀번호';

Restart-Service postgresql-x64-17

Restart-Service postgre→ 이렇게 하면 안나와서 탭으로 위와 같이 명령어 실행

디플로이.sh