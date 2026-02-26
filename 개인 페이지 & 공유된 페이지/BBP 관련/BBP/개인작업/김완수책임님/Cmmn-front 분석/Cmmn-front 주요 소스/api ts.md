# api.ts

### **1. `CustomApi` 클래스 개요**

- `axios`를 이용해 API 요청과 응답을 처리하는 클래스.
- 인증 헤더 추가, 요청/응답 인터셉터 설정, 파일 업로드/다운로드, 요청 취소 및 갱신 토큰 처리 등의 다양한 기능 포함.

---

### **2. 주요 코드 및 기능 설명**

### **(1) Imports**

```tsx
import axios, { AxiosInstance, Canceler } from 'axios';
import _ from 'lodash';
import { CustomApiModel, ParamType } from '../../../models';
import notify from './notify';
import qs from 'qs';
import useAuthStore from '../../store/auth';

```

- 필요한 라이브러리를 가져옵니다:
    - `axios`: API 요청 라이브러리.
    - `lodash`: 유틸리티 함수 제공 (`_.isEmpty`).
    - `qs`: 쿼리 문자열 직렬화 라이브러리.
    - `notify`: 인증 실패 시 사용자 알림을 관리하는 로직.
    - `useAuthStore`: 인증 상태를 관리하기 위한 스토어 (Pinia 또는 Vuex로 보임).

---

### **(2) `CustomApi` 클래스**

```tsx
class CustomApi implements CustomApiModel {
    #api;

```

- 클래스는 `CustomApiModel` 인터페이스를 구현하며, 내부 프라이빗 멤버 `#api`(axios 인스턴스)를 사용해 요청을 보냅니다.

---

### **(3) 생성자**

```tsx
constructor(api: AxiosInstance) {
    this.#api = api;

```

- Axios 인스턴스를 인자로 받아 이를 초기화합니다.

### **요청 인터셉터**

```tsx
api.interceptors.request.use(
    (config) => {
        config.headers['Authorization'] = localStorage.getItem(process.env.TOKEN_NAME + '');

        // 개발 모드에서 요청 로그 출력.
        if (process.env.DEV) {
            console.log(
                '%c [api request]',
                'color: red;',
                `(${config.method?.toUpperCase()}) ${config.url}`,
                config.method === 'get' ? config.params : config.data,
            );
        }
        return config;
    },
    (error) => {
        if (process.env.DEV) {
            console.log(error);
        }
        return Promise.reject(error);
    },
);

```

- 요청 전에 `Authorization` 헤더에 JWT 토큰을 추가.
- 개발 환경에서 요청 로그를 출력.
- 요청 오류 발생 시 이를 로그로 남기고, Promise를 통해 전달.

### **응답 인터셉터**

```tsx
api.interceptors.response.use(
    (response) => {
        if (process.env.DEV) {
            console.log('%c [api response]', 'color: blue', response.config.url, response);
        }
        return response;
    },
    async (error) => {
        if (process.env.DEV) {
            console.dir(error);
        }
        if (error.code === 'ECONNABORTED') {
            return;
        }
        // 인증 실패 처리
        if (error.response.status === 401) {
            useAuthStore().logout();
            notify.alert(
                '인증 실패',
                '로그인 정보가 없습니다. 로그인 페이지로 이동합니다.',
                () => window.location.href = process.env.LOGIN_PAGE + '',
            );
        } else if (error.response.status === 402) {
            try {
                if (await this.refreshToken()) {
                    return this.#api(error.config);
                } else {
                    return Promise.reject(error);
                }
            } catch (err: any) {
                notify.alert('로그인 만료', '자동 로그아웃 되었습니다.', () => {
                    localStorage.removeItem(process.env.TOKEN_NAME as string);
                    window.location.href = process.env.LOGIN_PAGE + '';
                });
            }
        }
        return Promise.reject(error);
    },
);

```

- 응답 성공 시 개발 환경에서 로그 출력.
- 인증 실패(`401`), 토큰 만료(`402`) 등의 상태 처리:
    - 인증 실패 시 사용자 로그아웃 및 로그인 페이지 리다이렉션.
    - 토큰 만료 시 `refreshToken`을 호출하여 토큰 갱신.

---

### **(4) API 메서드**

### **GET 요청**

```tsx
get(url: string, params = {}) {
    return this.#api.get(url, {
        params: params,
        paramsSerializer: (params) => {
            return qs.stringify(params, { allowDots: true });
        },
    });
}

```

- GET 요청을 처리하며, 파라미터를 `qs`를 통해 직렬화하여 전달.

---

### **POST 요청**

```tsx
post(url: string, params: object = {}) {
    return this.#api.post(url, params);
}

```

- POST 요청을 처리하며, 요청 데이터를 전송.

---

### **파일 업로드**

```tsx
postFile(url: string, params: ParamType = {}) {
    const formData = new FormData();
    Object.keys(params).forEach((key) => {
        formData.append(key, params[key]);
    });
    return this.#api.post(url, formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });
}

```

- 파일 업로드를 처리하며, 데이터를 `FormData`로 변환하여 전송.

---

### **파일 다운로드**

```tsx
getFile(url: string, params: object = {}) {
    if (_.isEmpty(params)) {
        return this.#api.get(url, {
            responseType: 'blob',
            cancelToken: new axios.CancelToken((c) => (this.cancel = c)),
        });
    } else {
        return this.#api.post(url, params, {
            responseType: 'blob',
            cancelToken: new axios.CancelToken((c) => (this.cancel = c)),
        });
    }
}

```

- 파일 다운로드를 처리하며, `responseType`을 `blob`으로 설정하여 바이너리 데이터를 받아옵니다.
- `cancelToken`을 설정하여 요청 취소 기능을 제공합니다.

---

### **토큰 갱신 (refreshToken)**

```tsx
async refreshToken(isRejoin?: boolean): Promise<boolean> {
    // 갱신 로직은 구현 생략.
    return false;
}

```

- 토큰 갱신 메서드로, 토큰이 만료되었을 때 호출.
- 실제 갱신 로직은 필요에 따라 구현해야 합니다.

---

### **(5) 요청 취소**

```tsx
cancel: Canceler | undefined;

```

- Axios의 `CancelToken`을 이용해 특정 요청을 취소할 수 있도록 구현.

---

### **3. 주요 기능 요약**

1. **Authentication**: Authorization 헤더를 통해 사용자 인증에 필요한 JWT 토큰 추가.
2. **Error Handling**: 인증 실패, 토큰 만료 등의 상황을 처리.
3. **파일 업로드/다운로드**: `FormData` 및 `blob` 타입을 활용한 파일 처리.
4. **요청 로그**: 개발 환경에서 요청/응답 환경 모니터링.
5. **API 추상화**: GET, POST 등 API 요청 기능을 표준화.