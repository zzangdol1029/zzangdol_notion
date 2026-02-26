# Cmmn-front 주요 소스

### **1. Button.scss**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\css\\Button.scss`
- **내용**: 버튼 스타일을 정의하는 SCSS 파일입니다. 다양한 버튼의 색상, 크기, 모양 등을 설정하며 프로젝트 전역에서 사용되는 버튼 컴포넌트의 스타일링을 담당합니다. 모듈화된 CSS 구조를 따를 가능성이 있습니다.

---

### **2. CardTable.vue**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\components\\global\\CardTable.vue`
- **내용**: Vue.js로 작성된 전역 컴포넌트입니다. 카드 형태로 데이터를 테이블 형식으로 출력하거나 보기 좋게 시각화하는 데 사용됩니다. 주로 재사용 가능한 UI 제공을 목적으로 설계됩니다.

---

### **3. Select.vue**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\components\\global\\Select.vue`
- **내용**: 선택 박스(드롭다운) 관련 동작과 UI를 제공하는 Vue.js 전역 컴포넌트입니다. 일반적으로, 사용자 입력 처리를 위해 사용되며 유동적인 옵션 목록 관리와 연결될 가능성이 높습니다.

---

### **4. auth.ts**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\store\\auth.ts`
- **내용**: 인증 관련 상태(State)를 관리하는 Vuex 상태 모듈(스토어)입니다. 사용자 로그인, 권한 확인, 토큰 관리 등 인증 및 사용자 세션 관련 데이터를 관리할 가능성이 큽니다.

---

### **5. api.ts**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\components\\core\\api.ts`
- **내용**: API 호출을 처리하기 위한 주요 파일입니다. Axios 또는 Fetch API와 같은 HTTP 클라이언트를 사용하여 서버와 데이터를 주고받는 기능을 가지고 있을 것으로 보입니다. 주로 공통 API 요청 로직을 포함합니다.

---

### **6. Tree.vue**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\components\\global\\Tree.vue`
- **내용**: 트리 구조 데이터를 렌더링하고 상호작용할 수 있게 만드는 Vue.js 전역 컴포넌트입니다. 예: 폴더 시스템, 계층적 데이터 표현 등에서 사용됩니다.

---

### **7. Checkbox.vue**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\components\\global\\Checkbox.vue`
- **내용**: 체크박스 UI 및 동작을 구현한 전역 컴포넌트입니다. 단독 사용 또는 리스트와 같은 다른 컴포넌트와 통합하여 다중 체크박스 선택 기능을 구현할 수 있습니다.

---

### **8. CodeSelect.vue**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\components\\global\\CodeSelect.vue`
- **내용**: 코드 값을 선택할 수 있는 드롭다운 컴포넌트로 보입니다. 예를 들어, 데이터베이스 코드 값이나 설정 값을 선택하는 데 사용될 수 있습니다.

---

### **9. notify.ts**

- **경로**: `C:\\workspace\\cmmn-front\\bbp-cmmn\\src\\components\\core\\notify.ts`
- **내용**: 알림(Notification) 관련 로직 파일입니다. 사용자에게 정보를 전달하기 위해 토스트(toast) 메시지 또는 팝업 알림을 표시하는 기능이 포함되어 있을 가능성이 높습니다.

[param.ts](Cmmn-front%20%EC%A3%BC%EC%9A%94%20%EC%86%8C%EC%8A%A4/param%20ts.md)

[api.ts](Cmmn-front%20%EC%A3%BC%EC%9A%94%20%EC%86%8C%EC%8A%A4/api%20ts.md)

[notify.ts](Cmmn-front%20%EC%A3%BC%EC%9A%94%20%EC%86%8C%EC%8A%A4/notify%20ts.md)

[util.ts](Cmmn-front%20%EC%A3%BC%EC%9A%94%20%EC%86%8C%EC%8A%A4/util%20ts.md)

[auth.ts](Cmmn-front%20%EC%A3%BC%EC%9A%94%20%EC%86%8C%EC%8A%A4/auth%20ts.md)

[node pinia.ts](Cmmn-front%20%EC%A3%BC%EC%9A%94%20%EC%86%8C%EC%8A%A4/node%20pinia%20ts.md)

[AttachFile.vue 샘플](Cmmn-front%20%EC%A3%BC%EC%9A%94%20%EC%86%8C%EC%8A%A4/AttachFile%20vue%20%EC%83%98%ED%94%8C.md)