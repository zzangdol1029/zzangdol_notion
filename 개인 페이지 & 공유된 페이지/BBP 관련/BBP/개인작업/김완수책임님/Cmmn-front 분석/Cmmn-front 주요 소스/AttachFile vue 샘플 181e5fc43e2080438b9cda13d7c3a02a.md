# AttachFile.vue 샘플

### 1. **`util`**

### 사용 위치:

```tsx
import { downloadFile, fileSize } from '../core/util';
import { FormValidateError } from '../core/util';

```

### 역할:

- **파일 다운로드, 파일 크기 포맷 변환 및 기타 유틸리티 함수 제공**
    - `downloadFile(context, fileId, fileName)`
        - 파일 다운로드용 유틸리티 함수입니다. `props.context`, `fileId`, `fileName`을 사용하여 특정 파일을 다운로드합니다.
    - `fileSize(size)`
        - 파일 크기를 사람이 읽을 수 있는 형태로 변환합니다. 크기 제한 표시 등과 같은 UI 요소에서 사용됩니다.
    - `FormValidateError`
        - 폼 검증과 관련된 에러 처리 클래스입니다. 폼에서 발생한 에러를 관리하고 검증 메시지를 보여주는 데 사용됩니다.

### 주요 호출 예:

```tsx
const attahFileDownload = (fileId: string, fileName: string) => {
  downloadFile(props.context, fileId, fileName);
};

const requiredValid = (val: File) => {
  if (!val && _.isEmpty(val)) {
    return '파일을 첨부해주세요.';
  }
  return true;
};

```

---

### 2. **`api`**

### 사용 위치:

```tsx
import api from '../core/api';

```

### 역할:

- **서버와의 HTTP 통신을 담당**
    - `api`는 주로 파일 업로드와 리스트 조회를 위한 `GET`, `POST` 요청을 수행합니다.
    - 파일 업로드 및 관리와 관련된 실제 서버 API 호출이 이루어집니다.

### 주요 호출 예:

```tsx
const addFile = (file: File) => {
  // 파일 업로드
  api.postFile(props.context + '/api/module/file', data)
    .then((res) => {
      fileList.value.push(res.data);
    })
    .finally(() => {
      uploading.value = false;
      updateModel();
    });
};

const search = () => {
  // 파일 리스트 조회
  api.get(props.context + '/api/module/file', param).then((res) => {
    fileList.value = res.data;
  });
};

```

### 관련된 메소드:

- `api.postFile(url, data)`
    - 파일 업로드를 수행합니다. `data`에 파일 정보와 관련된 정보를 전달합니다.
- `api.get(url, params)`
    - 지정된 URL 및 매개변수로 서버에서 데이터를 가져옵니다. 여기서는 저장된 파일 리스트를 불러오는 데 사용됩니다.

---

### 3. **`notify`**

### 사용 위치:

```tsx
import notify from '../core/notify';

```

### 역할:

- **사용자 알림을 위한 메시지 제공**
    - CRUD 작업 또는 검증 시, 사용자에게 즉각적인 알림 메시지를 보여줍니다.
    - 성공, 경고, 에러 등의 메시지를 UI 상에서 사용자가 볼 수 있도록 처리합니다.

### 주요 호출 예:

```tsx
removeFile(key: string | undefined) {
  // 파일 삭제 확인 메시지 띄우기
  notify.confirm('파일삭제', '파일을 삭제하시겠습니까?', () => {
    fileList.value.forEach(f => {
      if (_.isEmpty(key) || f.fileId == key) {
        f.action = 'D';
      }
    });
  });
};

const rejected = (rejectedEntries: rejectedEntriesType[]) => {
  // 파일 업로드 실패 시 에러 메시지 표시
  rejectedEntries.forEach((re) => {
    if (re.failedPropValidation == 'accept') {
      notify.error('첨부파일 형식을 확인 해 주시기 바랍니다.');
    } else {
      notify.error(`${re.file.name} : ${re.failedPropValidation}`);
    }
  });
};

```

### 제공되는 함수들:

1. **`notify.confirm(title, message, callback)`**
    - 제목과 메시지를 포함한 확인 대화상자를 보여줍니다. 사용자가 확인하면 `callback` 함수가 실행됩니다.
2. **`notify.error(message)`**
    - 에러 메시지를 화면에 표시합니다.
3. **`notify.systemError(message)`**
    - 시스템 관련 에러 메시지를 표시합니다.

---

### 요약

- **`util`**: 파일 크기 변환(`fileSize`) 및 다운로드(`downloadFile`)과 같은 일반 유틸리티 기능 제공.
- **`api`**: 서버와의 데이터 통신(`GET`, `POST`)을 통해 파일 업로드 및 리스트 조회 관리.
- **`notify`**: 사용자 알림 메시지(확인, 에러 등)를 표시하여 작업의 성공 여부나 경고를 알림.