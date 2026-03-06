# nexus 설치

## 🚀 Nexus 압축 파일 그대로 실행하여 이관하는 방법

이 방법은 새 서버에 **동일한 버전의 Java 환경**만 준비되어 있다면, 별도로 Nexus를 설치할 필요가 없어 마이그레이션 시간을 크게 단축할 수 있습니다.

### 1. 원본 서버 백업 파일 준비

앞서 논의된 대로, 다음 두 가지 폴더를 모두 포함하는 압축 파일을 만듭니다.

- **`sonatype-work`**: 모든 데이터(`blobs`, `db`, `etc` 등)가 포함된 작업 공간. (핵심)
- **`nexus`**: 실행 파일, 라이브러리, 환경 설정 스크립트가 포함된 애플리케이션 폴더.

### 2. 대상 서버 환경 구축

새 서버에 다음 두 가지 필수 환경만 준비합니다.

- **Java Development Kit (JDK):** 원본 서버와 **동일하거나 호환되는 버전**의 $\text{JDK}$가 설치되어 있어야 합니다. (Nexus 3는 일반적으로 $\text{JDK 8}$ 또는 $\text{JDK 11}$을 사용합니다.)
- **사용자 계정:** Nexus를 실행할 사용자 계정(일반적으로 `nexus`)을 생성합니다.

### 3. 압축 파일 복사 및 실행

1. **파일 복사:** 압축 파일(예: `nexus_app_data.tar.gz`)을 새 서버의 원하는 경로(예: `/opt/nexus`)로 복사합니다.
2. **압축 해제:** 압축 파일을 해제하여 `nexus` 폴더와 `sonatype-work` 폴더를 복원합니다.Bash
    
    `sudo tar -xzvf nexus_app_data.tar.gz -C /opt/`
    
3. **권한 설정:** 복원된 파일 및 폴더의 소유권을 $\text{Nexus}$ 실행 계정(`nexus`)에게 부여합니다.Bash
    
    `sudo chown -R nexus:nexus /opt/nexus
    sudo chown -R nexus:nexus /opt/sonatype-work`
    
4. **서비스 시작:** $\text{Nexus}$ 실행 사용자(`nexus`)로 전환한 후, 실행 스크립트를 사용하여 서비스를 시작합니다.Bash
    
    `sudo su - nexus
    /opt/nexus/bin/nexus start`
    

이 방법을 사용하면 **새 서버에 $\text{Nexus}$를 새로 설치하는 단계**를 건너뛰고 바로 기존 환경을 실행할 수 있습니다.