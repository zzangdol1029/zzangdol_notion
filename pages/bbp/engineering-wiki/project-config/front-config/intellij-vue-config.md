# intellJ VUE 설정

소유자: WANSOO KIM
최종 편집 일시: 2025년 4월 2일 오전 7:50

# 1. ESLINT 설정

![image.png](../../../../ai-learning/ai-advanced-course/week4-notes/image.png)

이 설정 화면은 **JetBrains 계열 IDE (예: WebStorm, IntelliJ 등)**의 `Vue` 관련 설정입니다. 정확히는 **TypeScript와 Vue의 통합 방식**을 설정하는 부분입니다.

---

### 📌 설정 경로:

`Languages & Frameworks > TypeScript > Vue`

---

### 🔧 Vue Service 설정 옵션 해석:

### 1. **Disabled**

- Vue와 TypeScript의 언어 서비스 기능을 **끄는 설정**
- **IDE 내부 검사만** 수행되고, Vue 언어 서버는 **작동하지 않음**

### 2. **Auto**

- Vue Language Server를 자동으로 **Takeover 모드**로 활성화
- 가능하면 외부 Vue Language Server 사용, 그 외에는 IDE 내부 검사 사용

### 3. **Classic TypeScript Service** *(현재 선택됨)*

- **전통적인 TypeScript 서비스**로 Vue 파일을 분석
- 하지만 **TypeScript 5.0 이상에서는 동작하지 않을 수 있음**
- 그럴 경우 **IDE 자체 검사만 사용**됨

---

### 🧠 요약 추천

| 목적 | 추천 설정 |
| --- | --- |
| 최신 Vue + TypeScript 호환성 | `Auto` (Takeover) |
| 예전 방식 유지 (TypeScript <5.0) | `Classic` |
| 언어 서비스 끄고 가볍게 쓰기 | `Disabled` |

---

필요에 따라 `Auto`로 바꾸는 것이 대부분의 최신 프로젝트에서는 가장 호환성이 좋습니다.

# 2.TS 설정

![image.png](../../../../ai-learning/ai-advanced-course/week2-notes/Linear%20Regression/image%201.png)

이 화면은 JetBrains 계열 IDE의 **TSLint 설정**입니다.

경로는:

`Settings > Languages & Frameworks > TypeScript > TSLint`

---

### 각 옵션 설명:

### ✅ **Disable TSLint**

- TSLint 완전히 비활성화
- 코드 스타일 검사 안 함

### ✅ **Automatic TSLint configuration**

- 프로젝트의 `tslint.json`을 자동 인식해서 사용
- 가장 일반적이고 추천되는 방식

### ✅ **Manual TSLint configuration**

- TSLint 버전, 설정 파일 위치 등을 수동으로 지정
- 커스텀 환경이 필요한 경우 사용

---

### ⚠️ 참고:

> TSLint는 공식적으로 Deprecated 됐고, 대부분의 프로젝트는 ESLint로 마이그레이션했습니다.
> 
> 
> JetBrains에서도 ESLint 사용을 더 권장합니다.
> 

---

### ✔️ 추천

- 새 프로젝트: `ESLint` 사용 권장
- 기존 TSLint 사용 중: `Automatic configuration` 선택 (기본 설정 인식용)

필요하면 TSLint → ESLint 마이그레이션 방법도 정리해드릴 수 있습니다.

# 3. TypeScript 설정

![image.png](../../../BBP/meeting-notes/entity-table-guide/image%202.png)

이 설정 화면은 **JetBrains IDE의 TypeScript 설정**입니다. 경로는:

> Settings > Languages & Frameworks > TypeScript
> 

---

### 🔧 설정 항목 해석:

### ✅ **Node interpreter**

- 현재 TypeScript 실행에 사용할 Node.js 경로
- 여기서는: `C:\Program Files\nodejs\node.exe` (버전 20.17.0)

### ✅ **TypeScript**

- TypeScript 버전 및 위치 설정
- 현재: `C:\workspaceReal\example-front\node_modules\typescript` (버전 4.9.5 사용 중)

### ✅ **TypeScript language service**

- TypeScript 관련 기능 활성화 (IDE 오류 표시, 자동완성 등)

### 하위 옵션:

- `☑ Show project errors`: 코드 내 타입 오류 등을 실시간으로 표시
- `☑ Show suggestions`: 자동완성 및 코드 추천 기능 사용
- `☐ Use types from server`: 외부 서버의 타입 정보 활용 (비활성화됨)
- `☑ Recompile on changes`: 코드 변경 시 자동으로 다시 컴파일

---

### 🧠 요약

- 프로젝트 내 TypeScript 버전(4.9.5)을 사용 중
- 코드 변경 시 자동 컴파일 설정됨
- 오류 및 자동완성 기능 활성화

---

필요하면 `Recompile on changes`가 정확히 어떤 동작을 하는지도 설명 가능합니다 (예: `.ts` → `.js` 실시간 변환 여부 등).

# 4. Prettier 설정

![image.png](../../../../ai-learning/ai-advanced-course/week2-notes/Linear%20Regression/image%203.png)

이 화면은 JetBrains IDE의 **Prettier 설정**입니다.

경로는:

> Settings > Languages & Frameworks > JavaScript > Prettier
> 

---

### 🔧 설정 내용 해석:

### ✅ **Manual Prettier configuration** (수동 설정 사용 중)

- Prettier 경로 수동 지정
- 현재 경로:
    
    `C:\workspaceReal\example-front\node_modules\prettier` (버전 2.8.8)
    

### ✅ **Run on 'Reformat Code' action**

- `Ctrl + Alt + L` 로 코드 정리 시 Prettier 사용

### ✅ **Run for files**

- Prettier가 적용될 파일 확장자들 설정됨:

```bash
bash
복사편집
**/*.{js,ts,jsx,tsx,cjs,cts,mjs,mts,vue,astro}

```

→ JS/TS 전종류, Vue, Astro까지 포함

### ✅ **Run on save**

- 파일 저장 시 자동으로 Prettier 실행됨

---

### 🧠 요약:

- `Prettier` 수동 구성 사용 중 (`node_modules` 내 패키지)
- `.vue`, `.ts`, `.astro` 등 광범위한 파일 확장자에 적용됨
- 저장 시 자동 포맷 + 코드 정리 시 자동 포맷 활성화

---

이대로 유지해도 충분히 잘 작동하며, 팀 프로젝트에서도 동일 설정 공유하면 좋습니다.

필요하면 `.prettierrc` 예시도 드릴 수 있어요.

# 5. ESLint 설정

![image.png](../../../BBP/personal-work/lee-jiyoung/notes/reference/image%204.png)

이 화면은 JetBrains IDE의 **ESLint 설정**입니다.

경로는:

> Settings > Languages & Frameworks > JavaScript > Code Quality Tools > ESLint
> 

---

### 🔧 설정 내용 해석:

### ✅ **Manual ESLint configuration** (수동 구성 사용 중)

- `node_modules/eslint`에 설치된 ESLint 사용 (버전: 8.57.1)
- 프로젝트 루트 기준 자동 `.eslintrc`, `.eslintignore` 탐색 사용 중

### ✅ **Configuration File**

- `Automatic search` 사용 (가까운 `.eslintrc.*` 파일 자동 탐색)

### ✅ **Run for files**

```bash
bash
복사편집
**/*.{js,ts,jsx,tsx,cjs,cts,mjs,mts,html,vue}

```

- ESLint가 실행될 확장자 목록 지정

### ✅ **Run eslint --fix on save**

- 파일 저장 시 자동으로 `eslint --fix` 실행
    
    → 스타일 자동 수정
    

---

### 🧠 요약:

- ESLint 수동 설정 중 (`node_modules` 사용)
- `.eslintrc` 자동 탐색
- `.vue`, `.ts`, `.html` 등 주요 파일 모두 포함
- 저장 시 자동으로 오류 수정 (`-fix`)

---

이 설정은 실전 환경에서도 이상적입니다.

`.eslintrc`에만 규칙 잘 정리되어 있으면 그대로 팀 프로젝트에 써도 무방합니다.

필요 시 `.eslintrc.js` 템플릿도 제공해드릴 수 있어요.