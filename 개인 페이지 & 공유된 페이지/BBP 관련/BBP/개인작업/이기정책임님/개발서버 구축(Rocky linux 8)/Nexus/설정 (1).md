# 설정 (1)

- 공식문서: [https://help.sonatype.com/en/using-nexus-repository.html](https://help.sonatype.com/en/using-nexus-repository.html)
- 참고문서: [https://sg-choi.tistory.com/123](https://sg-choi.tistory.com/123)

---

## Blob Stores 생성

- 설정 > Repository > Blob Stores > Create blob store
- Type : File
- Name : bbp-npm
- Path : /home/nexus/app/sonatype-work/nexus3/blobs/bbp-npm (기본값)

---

## Repositories 생성

- 설정 > Repositories > Create repository > npm (proxy)
    - Name : npm-registry
    - Remote storage : https://registry.npmjs.org/
    - Blob store : bbp-npm
- 설정 > Repositories > Create repository > npm (hosted)
    - Name : npm-private
    - Blob store : bbp-npm
- 설정 > Repositories > Create repository > npm (group)
    - Name : npm-group
    - Blob store : bbp-npm
    - Members : npm-registry, npm-private

---

## **Realms 설정**

- 설정 > Security > Realms
- npm Bearer Token Realm을 Active 영역으로 이동
- 이 설정을 해주지 않으면 npm publish시 “publish Failed PUT 401” 오류 발생

---

## **Roles 추가**

- 설정 > Security > Roles > Create role
- 사용자 (npm-client)
    - Role ID, Role name : npm-client
    - Privilleges
    - nx-repository-view-npm-*-browse
    - nx-repository-view-npm-*-read
- 배포자 (npm-publisher)
    - nx-repository-view-npm-npm-private-*
    - Role ID, Role name : npm-publisher
    - Privilleges
    - Roles : npm-client

---

## **계정 추가**

- 설정 > Security > Users > Create local user
- 사용자 (npm-client)
    - ID : npm-client
    - PW : kistibbp!0104
    - Role : npm-client
- 배포자 (npm-publisher)
    - ID : npm-publisher
    - PW : kistibbp!0104
    - Role : npm-publisher

---

## **npm publish**

- npm login -–registry=http://<서버_주소>:8081/repository/npm-private/
    - ID : npm-publisher
    - PW : kistibbp!0104
- registry 주소 맨 끝에 ~/npm-private/ 끝에 /를 붙이지 않으면 오류 발생
- npm publish 명령어 입력하면 nexus에 올라감.