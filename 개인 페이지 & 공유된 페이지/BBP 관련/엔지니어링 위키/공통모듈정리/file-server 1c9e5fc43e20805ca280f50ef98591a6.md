# file-server

소유자: WANSOO KIM
최종 편집 일시: 2025년 4월 3일 오후 7:09

공통모듈 : file-module 기능으로 실행되어있는 file-server를 호출한다.

file-server : 요청하는 WAS서버에 파일을 임시로 저장하고, 5초에 한번씩 배치를 통하여 file-server로 올린다.

1. file-server application.yml 파일의 valid-client에 가 서버의 application명을 입력한다.
2. [http://파일서버IP:9103/fs/api/clientKey/manager](http://localhost:9103/fs/api/clientKey/manager) 를 활용하여 파일서버에 clientKey를 등록/발급

      각 application application.yml에 clientKey 입력

dev : `YIUg30NVg2d7zAJ1I63q-V9fMQ5DorLTPz8FuJDQ7qU=`

user : `YIUg30NVg2d7zAJ1I63q-fEi98BiB0mlOzmKD0hyu8w=`

research : `Jx1eLwV_JR9qs7SjsRolOrLm_gnMj8PF0FXuGj3pbOo=`

manager : `Gy1MBJeae8iy32l6ifyUnHJjszjgMWJgLDW6pxP6rfg=`

example : eCoSjXYlhXQohLlbsBABgP-ckPehgaZWDfRjLtiP1dw=

각 application 서버에 임시 파일 적재 → 저장 시 데이터변경 → 5초에 한번씩 file_module을 통해서 파일서버 프로그램으로 첨부파일 전송

첨부파일 동작 방식

1. Client
2. WEB
3. WAS
4. FileServer