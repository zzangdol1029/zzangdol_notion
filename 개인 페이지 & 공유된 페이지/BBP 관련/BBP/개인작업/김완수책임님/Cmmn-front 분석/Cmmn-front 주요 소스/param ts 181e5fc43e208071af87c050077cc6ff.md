# param.ts

### 코드 주요 구조 및 역할

이 파일은 Pinia를 사용해 상태 관리를 구현한 Store 모듈입니다. 주로 페이지네이션 및 검색 파라미터를 저장하고 관리하는 역할을 합니다.

---

### 주요 구성 요소

### 1. **Imports**

```tsx
import { defineStore } from 'pinia';
import { ref } from 'vue';
import { Pagination } from '../../models';

```

- `pinia`의 `defineStore`를 사용하여 상태 관리를 정의합니다.
- Vue의 `ref`를 통해 반응형 상태를 만듭니다.
- `../../models` 경로로부터 `Pagination` 타입을 가져옵니다.

---

### 2. **Store 정의**

```tsx
const useParamStore = defineStore('param', () => {

```

- Pinia Store를 정의하며 이름은 `'param'`으로 설정됩니다.
- 아래 상태와 메서드를 포함합니다.

---

### 3. **State**

```tsx
const pagingParam = ref<Pagination>();
const searchParam = ref();

```

- `pagingParam`: 페이지네이션 정보를 저장합니다(타입: `Pagination`).
- `searchParam`: 검색 파라미터 데이터를 저장합니다.

---

### 4. **Actions**

```tsx
function saveParams(paging: Pagination, search: object) {
  pagingParam.value = paging;
  searchParam.value = search;
}

```

- `saveParams`: 페이지네이션 정보와 검색 파라미터를 입력받아 각각의 상태를 업데이트합니다.

```tsx
function resetParams() {
  pagingParam.value = {};
  searchParam.value = {};
}

```

- `resetParams`: 상태를 초기화(빈 객체로 설정)합니다.

---

### 5. **Export**

```tsx
export default useParamStore;

```

- 정의된 Store를 기본 내보내기로 제공합니다.

---

### 전체 코드

```tsx
import { defineStore } from 'pinia';
import { ref } from 'vue';
import { Pagination } from '../../models';

const useParamStore = defineStore('param', () => {
  // state
  const pagingParam = ref<Pagination>();
  const searchParam = ref();

  // actions
  function saveParams(paging: Pagination, search: object) {
    pagingParam.value = paging;
    searchParam.value = search;
  }

  function resetParams() {
    pagingParam.value = {};
    searchParam.value = {};
  }

  return { pagingParam, searchParam, saveParams, resetParams };
});

export default useParamStore;

```

---

### 사용 목적

- **페이지 상태 저장:** 페이지네이션 데이터(`pagingParam`)를 유지하며 리스트 페이지를 새로고침하거나 전환할 때도 상태를 보존할 수 있습니다.
- **검색 상태 저장:** 사용자가 입력한 검색 파라미터(`searchParam`)를 보존함으로써, 페이지를 재방문하거나 반복 작업 시 데이터 손실을 방지합니다.

---

### 관련 파일 및 의존성

- **`Pagination` 모델:** 파일에서 사용하는 `Pagination` 타입은 `../../models` 경로에서 가져옵니다. 이 모델이 페이지네이션 데이터를 정의한 인터페이스 혹은 클래스일 가능성이 높습니다.