# cmmn_front 분석

날짜: 2025년 1월 20일

src/
├── components/
│    ├── core/
│    │     ├── api.ts
│    │     ├── notify.ts
│    ├── global/
│    │     ├── CardTable.vue
│    │     ├── Select.vue
│    │     ├── Tree.vue
│    │     ├── Checkbox.vue
│    │     ├── CodeSelect.vue
│    ├── module/
│    │     ├── CkEditor.vue
├── css/
│    ├── Button.scss
├── store/
│    ├── auth.ts

1. 주요 디렉토리 및 파일 설명
(1) components
components 폴더는 프로젝트에서 UI 컴포넌트를 구성하는 주요 파일들이 포함되어 있습니다.
core/:
api.ts: API 통신을 처리하는 유틸리티 파일로 보입니다.
예: GET이나 POST 메서드를 사용하여 서버와 데이터를 주고받는 기능 제공.
notify.ts: 알림(notification)과 관련된 기능을 정의하는 것으로 추측됩니다.
global/:
재사용 가능한 범용 컴포넌트가 모여 있는 폴더로 추측됩니다.
CardTable.vue: 카드를 기반으로 테이블 형태의 UI를 제공합니다.
Select.vue: 드롭다운을 구현한 범용 Select 컴포넌트로 보입니다.
Tree.vue: 계층적(트리 구조) 데이터를 보여주는 UI 컴포넌트입니다.
Checkbox.vue: 체크박스를 구현한 컴포넌트입니다.
CodeSelect.vue: API와 연동된 선택형 드롭다운을 제공하는 커스텀 컴포넌트입니다.
module/:
특정 기능(예: CKEditor와 같은 서드파티 툴)을 위한 컴포넌트를 포함한 폴더로 보입니다.
CkEditor.vue: WYSIWYG 에디터인 Hyperlink removed for security reasons를 래핑해 사용하는 Vue 컴포넌트.

(2) css
css/ 폴더는 스타일시트를 포함합니다.
Button.scss:
버튼 스타일에 대한 SCSS 파일. 버튼과 관련된 색상, 크기 및 전반적인 디자인이 정의되어 있을 것으로 보입니다.

(3) store
store/ 폴더는 상태 관리를 위한 Vuex 또는 Pinia와 같은 상태 관리 라이브러리를 사용하는 모듈을 포함합니다.
auth.ts:
인증 관련 상태 관리 모듈.
사용자 로그인/로그아웃, 인증 토큰 또는 사용자 데이터와 관련되어 있을 가능성이 높습니다.

1. 프로젝트 분석
(1) UI 중심의 Vue 컴포넌트 기반 구조
컴포넌트 분리:
global 폴더의 다양한 컴포넌트를 통해 자주 재사용되는 UI 요소를 정의.
module 폴더는 특정 기능에 맞는 서드파티 라이브러리를 Wrapping하여 Vue 컴포넌트로 활용.
Quasar UI Framework 활용:
글로벌 컴포넌트(CodeSelect.vue)에서 q-select 등 Quasar 컴포넌트를 사용한 흔적이 있어, Quasar가 이 프로젝트 전반에 사용 중인 메인 UI 프레임워크일 가능성이 높음.

(2) TypeScript 사용
컴포넌트 및 상태 관리 파일들이 TypeScript를 사용하여 작성되었습니다.
이를 통해 강한 타입 정의가 가능하며, 코드 안정성 및 가독성이 향상된 프로젝트로 보입니다.

(3) API 호출 관리
api.ts:
API 호출을 위한 유틸리티 파일로, 프로젝트 전반에서 사용되는 공통 HTTP 로직을 중심으로 구성된 것으로 보입니다.
비슷한 방식으로 알림을 처리하기 위한 notify.ts도 존재합니다.

(4) 상태 관리
store/auth.ts:
인증과 관련된 글로벌 상태를 관리합니다.
로그인 사용자 정보 확인, 인증 처리 등을 위한 API 호출도 포함될 가능성이 있습니다.
이 파일은 Vuex 또는 Pinia와 같은 상태 관리 도구를 활용했을 것으로 보입니다.

마무리
이 Vue.js 프로젝트는 재사용 가능한 컴포넌트 기반이며, Quasar UI 프레임워크와 TypeScript를 조합해 사용하고 있습니다.
글로벌 컴포넌트 구조와 모듈화된 API, 상태 관리 등이 깔끔하게 설계되어 확장성이 높은 프로젝트로 보입니다.
추가로 특정 파일이나 코드 실행에 대해 더 궁금하신 점이 있다면 말씀해주세요! 😊