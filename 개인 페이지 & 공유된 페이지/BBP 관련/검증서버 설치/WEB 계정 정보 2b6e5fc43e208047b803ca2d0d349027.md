# WEB 계정 정보

nexus : 192.168.130.87:8081 

- admin / Cloud12#$
- kistibbp / kistibbp!0104

jenkins : 192.168.130.87:8080

- admin / Cloud12#$
- kistibbp / kistibbp!0104

gitlab : 192.168.130.87:8082

- root / Cloud12#$

redis

redis12#$

87번서버 file server storage를 위해  /data/storage/fs → /storage/fs 심볼릭링크

nohup java -jar -Dspring.**profiles.active**=test -Dserver.**address**=192.168.130.87 -Dserver.**port**=9102 ./bbp-eureka.jar > `/logs/eureka/eureka.log`a 2>eureka &

APP_NAME=eureka
JAR_PATH="${WORKSPACE}/eureka/build/libs/bbp-${APP_NAME}.jar"
TARGET_DIR="/app/backend"

echo ">>> WAS서버로 복사"
scp $JAR_PATH $TARGET_DIR/bbp-$APP_NAME.jar

echo ">>> 배포 스크립트 실행"
$TARGET_DIR/bbp-deploy.sh ${APP_NAME} 9102

ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQC5QDQ9/6stCosOtyN6LZNa7bccviOEhQHKtvtI06IbhqKumQF+EXaEj1xg/AFiLXD3Q34EkCWslnh/NkNjXxTKx9DNO3hmFhpR9yYbZmvMCAP7tVJcqrDXO/NBpvNr4C92pDqrDwlGOJIRgcGf4AtDL082REC0P4aF37qp7gWfa90QYS+FSI3Cb+eTt8/byBLizTZW9yiKeIWBnqODV3zg8h7n6NcskeCx1IIxQ01Khga2+xG072WOM1eOyRouI3yYPP5kMwuFZwfY8yv3VLVsfQ3Ij+ooqS42Bf8bbkqTh7uAyUFxcsxV7xdTYyShiDraJ7HbpYujhr9IP/eC38Cuo+fdjyPSDLtMpGzMme4bXhYBZrnm6DjmUeQZoIJAz8yeotTkcmRL+92GuE0AiADMiFtAuC73vNvkF38wvbd0F3W2XKtDYFijLV2AhtbnQGucBrYXq6PGJtyF3zntgS4tLC09zOCI40KGIRVgNte4fl/HsvwImUl80ijHJYMWTg8= jenkins@btcs001

87→87 jenkins → ssh kistibbp 로 접속

user, userfront