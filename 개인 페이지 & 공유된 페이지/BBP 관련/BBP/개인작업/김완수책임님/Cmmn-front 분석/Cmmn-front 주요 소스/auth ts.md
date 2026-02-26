# auth.ts

`auth.ts` 파일은 인증과 관련된 상태 관리와 기능들을 정의한 파일입니다. Pinia 상태 관리 라이브러리를 사용하여 작성되었고, `useAuthStore` 이름으로 인증에 필요한 상태 및 동작들을 제공합니다. 아래는 주요 내용을 설명합니다.

---

### **파일 구성**

1. **패키지 및 라이브러리 로드**
    
    ```tsx
    import { defineStore } from 'pinia';
    import api from '../components/core/api';
    import notify from '../components/core/notify';
    import { User } from '../../models';
    import { ref } from 'vue';
    import _ from 'lodash';
    import { useRouter } from 'vue-router';
    
    ```
    
    - **`pinia`**: 상태관리를 위해 사용됩니다.
    - **`api`**: API 호출 관련 기능들이 정의된 파일을 참조합니다.
    - **`notify`**: 알림 메시지를 보여주기 위해 사용됩니다.
    - **`lodash`**: 편리한 유틸리티 함수들을 사용하기 위한 라이브러리입니다.
    - **`vue-router`**: 페이지 이동에 사용합니다.
    - **`User`** 타입은 `models` 디렉토리에서 가져오며, 사용자 객체를 정의합니다.

---

1. **`auth` 스토어 생성**
Pinia의 `defineStore`를 통해 `auth`라는 이름의 스토어를 정의합니다.
    
    ```tsx
    const useAuthStore = defineStore('auth', () => {
    
    ```
    

---

1. **상태와 라우터 구성**
    
    ```tsx
    const router = useRouter();
    const auth = ref<User>({});
    
    ```
    
    - `auth`: 현재 사용자 정보(`User` 타입)를 저장합니다. 기본적으로 빈 객체입니다.
    - `router`: Vue Router를 사용하여 페이지 이동 기능을 지원합니다.

---

1. **`actions` 정의**
    
    ### (1) **로그인**
    
    ```tsx
    async function login({ userId, pswd }: { userId: string; pswd: string }) { ... }
    
    ```
    
    - 인증 API 호출:
        
        ```tsx
        const res = await api.post(`/${process.env.CERT_NAME}/api/login`, { userId: userId, pswd: pswd });
        
        ```
        
        - 사용자 ID와 비밀번호를 서버에 제출합니다.
        - 인증 성공 시, 반환된 `accessToken` 값을 로컬 스토리지에 저장합니다:
            
            ```tsx
            localStorage.setItem(process.env.TOKEN_NAME as string, res.data.accessToken);
            
            ```
            
    - 에러 처리:
        - 사용자 비밀번호 오류, 계정 미등록, 계정 잠금 등 다양한 상태를 처리하며 적절한 알림 메시지를 표시합니다.
    - 성공 후 처리:
        - 사용자 정보를 가져오는 `info` 함수를 호출합니다.
        - 인증 완료 후 메인 페이지(`'/'`)로 이동합니다.
    
    **예외 처리**
    
    ```tsx
    if (err.response.status === 404) {
        notify.error('등록되지 않은 사용자입니다. 관리자에게 문의해주세요.');
    }
    // 기타 에러 메시지 처리
    
    ```
    
    ### (2) **로그아웃**
    
    ```tsx
    async function logout() {
       api.get(`/${process.env.CERT_NAME}/api/logout`);
       localStorage.removeItem(process.env.TOKEN_NAME as string);
       auth.value = {};
    }
    
    ```
    
    - 서버에 로그아웃 요청을 보냅니다.
    - 로컬 스토리지에서 토큰을 제거하고 인증 상태를 초기화합니다.
    
    ### (3) **사용자 정보 가져오기**
    
    ```tsx
    async function info(): Promise<User> { ... }
    
    ```
    
    - `auth.value`에 사용자 정보가 없으면 `dataRefresh`를 호출해 업데이트합니다.
    - 항상 사용자 정보(`auth.value`)를 반환합니다.
    
    ### (4) **데이터 리프레시**
    
    ```tsx
    async function dataRefresh() {
       if (_.isEmpty(localStorage.getItem(process.env.TOKEN_NAME as string))) {
           auth.value = {};
           return;
       }
    
       const res = await api.get(`/${process.env.CERT_NAME}/api/info`);
       if (res) {
           auth.value = res.data;
           Object.freeze(auth.value);
       }
    }
    
    ```
    
    - 사용자의 인증 상태를 새로고침하여 최신 정보를 가져옵니다.
    - 토큰이 없으면 로그아웃 상태로 간주합니다.
    - `auth.value`를 읽기 전용(`freeze`)으로 설정하여 데이터를 외부에서 수정하지 못하도록 방지합니다.

---

### **주요 기능 요약**

- **로그인 (`login`)**
    - 사용자 인증을 위한 API 호출
    - 인증이 성공하면 사용자의 토큰을 로컬 스토리지에 저장하고, 사용자 정보를 갱신합니다.
    - 로그인 후 지정된 페이지로 이동합니다.
- **로그아웃 (`logout`)**
    - 인증 해제 및 로컬 스토리지 초기화
- **사용자 정보 관련 함수**
    - `info`: 현재 사용자 정보를 반환
    - `dataRefresh`: 인증 정보를 API를 통해 새로고침

---

### **유용한 코드 정보**

1. **환경 변수 사용**
    - `process.env.CERT_NAME`
    - `process.env.TOKEN_NAME`
    - 환경 변수는 `quasar.config.js`에서 설정된 값으로, 다른 환경(production, development)에서 유동적으로 작동합니다.
2. **Lodash 활용**
    - `_.isEmpty`를 통해 객체나 값이 비어있는지 확인합니다.
3. **객체 동결**
    - `Object.freeze`를 사용하여 사용자 정보가 수정되지 않도록 보장합니다.

---

이 파일은 Vue 3 및 Pinia 환경에서 인증 관련 기능을 제공하는 핵심 모듈입니다. `login`, `logout`, 사용자 정보 관리 등의 로직을 직관적으로 정의하여 재사용성이 뛰어나고 확장 가능한 구조를 갖추고 있습니다.