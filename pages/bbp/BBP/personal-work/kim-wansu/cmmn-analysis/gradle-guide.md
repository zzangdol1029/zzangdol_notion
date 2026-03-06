# gradle 설명

### **1. 플러그인 설정**

```
plugins {
    id 'java-library'
}

```

- **`java-library`**: Gradle의 Java 라이브러리 플러그인을 활성화합니다. 이 플러그인은 기존 `java` 플러그인을 확장하여 API와 Implementation 분리를 지원합니다.
- 이 프로젝트는 Java 코드를 포함하는 라이브러리로 동작합니다.

---

### **2. 프로젝트 설정**

```
group = 'kr.re.bbp'
version = '1.0-SNAPSHOT'

```

- **`group`**: 이 프로젝트의 그룹 ID로, 주로 패키지 경로 형식을 따릅니다.
- **`version`**: 프로젝트의 현재 버전을 지정합니다. `SNAPSHOT`은 아직 릴리즈되지 않은 개발 단계의 버전을 나타냅니다.

---

### **3. 의존성 관리**

```
dependencies {
    ...
}

```

- **`testImplementation`**: 테스트 시 클래스를 로드할 때 필요한 라이브러리를 정의합니다.
    - **`org.junit:junit-bom`** 및 **`org.junit.jupiter:junit-jupiter`**: JUnit 5 기반의 테스트 라이브러리입니다.
- **`api`**: 이 모듈을 사용하는 다른 모듈이 해당 의존성에 접근할 수 있도록 설계된 공개 의존성입니다.
    - 예: `org.springframework.boot:spring-boot-starter-mail`, `org.apache.commons:commons-lang3` 등.
- **`implementation`**: 현재 모듈에만 필요한 의존성을 정의합니다. 외부 모듈에는 노출되지 않습니다.
    - 예: `spring-webflux`, `reactor-netty-http`, `spring-security-crypto` 등은 내부 구현에 사용됩니다.

---

### **4. 테스트 설정**

```
test {
    useJUnitPlatform()
}

```

- **`useJUnitPlatform()`**: Gradle이 JUnit 5에 적합한 환경에서 테스트를 실행하도록 설정합니다.

---

### **5. JAR 및 BootJar 설정**

```
bootJar {
    enabled = false
}

jar {
    enabled = true
    archiveFileName = 'kisti-core.jar'
}

```

- **`bootJar`**: Spring Boot 애플리케이션에서 실행 가능한 JAR 파일을 생성하는 작업을 비활성화합니다. 이는 이 모듈이 라이브러리로 작동함을 의미합니다.
- **`jar`**: 일반 JAR 파일을 활성화하며, 아카이브 파일 이름으로 `kisti-core.jar`를 설정합니다.

---

### **6. 퍼블리싱 설정**

```
publishing {
    repositories {
        ...
    }
    publications {
        ...
    }
}

```

### **6.1. 저장소 설정**

```
repositories {
    maven {
        if (version.toString().endsWith('SNAPSHOT')) {
            url '<http://192.168.0.23:8081/repository/maven-snapshots>'
        } else {
            url '<http://192.168.0.23:8081/repository/maven-releases>'
        }
        allowInsecureProtocol true
        credentials {
            username 'kistibbp'
            password 'kistibbp!0104'
        }
    }
}

```

- **저장소 URL 설정**:
    - `SNAPSHOT` 버전은 `maven-snapshots` 저장소로 배포됩니다.
    - 릴리스 버전은 `maven-releases` 저장소로 배포됩니다.
- **`allowInsecureProtocol true`**: HTTPS가 아닌 HTTP 사용을 허용합니다.
- **`credentials`**: 배포 시 Maven 저장소에 접근하기 위한 인증 정보가 설정되어 있습니다.

### **6.2. 퍼블리케이션 설정**

```
publications {
    mavenPublication(MavenPublication) {
        from components.java
        versionMapping {
            ...
        }
    }
}

```

- **`mavenPublication`**: Java 컴포넌트를 기반으로 Maven 퍼블리케이션을 정의합니다.
- **`versionMapping`**: 런타임 및 API 클래스 경로를 정의하여 의존성 관리에 사용됩니다.

---

### **정리**

이 `build.gradle` 파일은 다음과 같은 목적을 가지고 있습니다:

1. Java 기반 라이브러리 모듈을 구성합니다.
2. 테스트 및 의존성을 관리하여 JUnit 5와 Spring 관련 프레임워크를 사용합니다.
3. 실행 가능한 JAR 대신 일반 JAR 형태로 빌드되며, 이름은 `kisti-core.jar`로 설정됩니다.
4. 로컬 Maven 저장소에 릴리스 또는 스냅샷 버전을 배포하며 인증 정보를 포함합니다.