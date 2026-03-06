# 설정

# 깃랩 webhook 설정

## 플러그인 설치

![image.png](../../../../../../ai-learning/ai-advanced-course/week4-notes/image.png)

# Pipe Line 설정

## Gitlab 설정 중

- 웹훅 설정 중 invalid url given이라면서 설정이 안됨.
    
    ![image.png](../../../../../../ai-learning/ai-advanced-course/week2-notes/Linear%20Regression/image%201.png)
    
- gitlab 10 버전이후로 localhost로 보내는 webhook을 막아두도록 기본 설정이 되어있음.
    
    ![image.png](../../../../meeting-notes/entity-table-guide/image%202.png)
    
- Admin area → Settings → network → outbound requests에서 Allow  … webhooks 체크해주면 됨.
    
    

## Jenkins 설정 중

- jdk를 인식하지 못함
    
    ![image.png](../../../../../../ai-learning/ai-advanced-course/week2-notes/Linear%20Regression/image%203.png)
    
- jenkins 관리 > tools > jdk installations 를 추가해주면
    
    ![image.png](../../../lee-jiyoung/notes/reference/image%204.png)
    
- jdk를 인식하고 gradle 실행은 하지만 compiler가 없다는 에러가 나옴
    
    ![image.png](config/image%205.png)
    
- 알고보니 jdk만 설치해놓고 jre는 설치를 안했었음.
    
    ```bash
    ## 17 version에 맞는 jre 패키지 검색
    $ dnf search java-17-openjdk
    Last metadata expiration check: 0:21:46 ago on Fri 27 Sep 2024 12:50:24 PM KST.
    ========================================================================================================= Name Exactly Matched: java-17-openjdk =========================================================================================================
    java-17-openjdk.x86_64 : OpenJDK 17 Runtime Environment
    ============================================================================================================= Name Matched: java-17-openjdk =============================================================================================================
    java-17-openjdk-demo.x86_64 : OpenJDK 17 Demos
    java-17-openjdk-demo-fastdebug.x86_64 : OpenJDK 17 Demos optimised with full debugging on
    java-17-openjdk-demo-slowdebug.x86_64 : OpenJDK 17 Demos unoptimised with full debugging on
    **java-17-openjdk-devel.x86_64 : OpenJDK 17 Development Environment**
    java-17-openjdk-devel-fastdebug.x86_64 : OpenJDK 17 Development Environment optimised with full debugging on
    ...
    java-17-openjdk-headless.x86_64 : OpenJDK 17 Headless Runtime Environment
    java-17-openjdk-headless-fastdebug.x86_64 : OpenJDK 17 Runtime Environment optimised with full debugging on
    ...
    
    $ dnf install **java-17-openjdk-devel.x86_64**
    ```
    
- 설치 이후에 빌드 잘 돌아감
    
    ![image.png](../../../../../../ai-learning/ai-advanced-course/week3-notes/image%206.png)
    

# 어플리케이션 배포

<aside>
⚠️

## 아래 두 가지 설정은 원래 하면 안되지만…

- 소상공인 빅데이터 플랫폼의 경우 개발 서버가 여러 대이고 젠킨스가 설치되어있는 서버와 어플리케이션을 서빙하는 서버가 달라서 ssh를 이용해서 계정을 바꿔서 서버에 접근했기 때문에 문제가 없었으나, 현 상황에서는 jenkins 계정으로 스크립트를 진행해야 하기 때문에 /home/kistibbp/app 의 권한을 777로 설정해둠.
- jenkins는 패스워드 입력 없이 root 계정으로 변경 가능하도록 설정함.
    - 참고문서: [https://pinetreeday.tistory.com/190](https://pinetreeday.tistory.com/190)
- kistibbp에 모든 명령어를 패스워드 입력 없이 할 수 있도록 설정함.
</aside>

# TO-DO

- 현재 개발 서버는 한 대의 서버로 jenkins와 webserver, was를 함께 쓰기 때문에 ssh agent가 필요없으나 이후 서버가 나뉘게 되면 필요함.