# util.ts

### 주요 내용 요약

### 1. **`FormValidateError` 클래스**

- **목적**: 폼에 대한 에러 정보를 관리하기 위한 클래스입니다.
- **주요 메소드 및 속성**:
    - `init()`: 초기화 메서드. 기존의 `errors` 및 `componentErrors` 리스트를 초기화합니다.
    - `setErrors()`, `setCompErrors()`: 각각 backend와 component로부터 전달받은 에러를 설정합니다.
    - `clear()`, `clearCompError()`: 제공된 필드와 관련된 에러를 제거합니다.
    - `isError`, `isCompError`: 특정 필드에 오류가 있는지 확인합니다.
    - `message()`: 특정 필드의 오류 메시지를 반환합니다.

### 2. **유틸리티 함수**

- **`checkCodeParam`**
    - JSON 형식의 `param` 객체를 클론하여 특정 조건에 따라 불필요한 키를 제거합니다.
    - `attachFiles` 키는 포함되도록 추가 조건이 설정되어 있습니다.
- **`isDate`**
    - 입력 값이 유효한 날짜 형식(`YYYY-MM-DD`)인지 검증합니다.
    - 올바르지 않은 경우 문자열 메시지를 반환합니다.
- **`validate`**
    - 값의 필수 여부 및 사용자 정의 추가 검증 함수를 포함하여 값의 유효성을 확인합니다.
- **`fileSize`**
    - 파일 크기를 사람이 읽기 쉬운 형식(KB, MB 등)으로 변환합니다.
- **`downloadFile` & `downloadUrl`**
    - 파일 ID 및 파일 이름 기반으로 파일을 다운로드합니다.
    - 다운로드 진행 상태를 `Quasar Notify`를 이용해 사용자에게 알립니다.

---