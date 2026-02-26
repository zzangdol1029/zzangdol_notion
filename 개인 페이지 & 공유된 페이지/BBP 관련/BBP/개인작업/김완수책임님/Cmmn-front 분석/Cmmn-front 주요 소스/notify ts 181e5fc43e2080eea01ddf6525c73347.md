# notify.ts

### 주요 구성 요소

### 1. **Imports**

```tsx
import { Dialog, Notify, QBtnProps } from 'quasar';

```

- **`Dialog`**: 다이얼로그(팝업 창) 메시지를 표시하는 데 사용됩니다.
- **`Notify`**: 사용자에게 간단한 알림(토스트 메시지)을 표시하는 데 사용됩니다.
- **`QBtnProps`**: 버튼 속성의 타입을 정의하기 위한 Quasar 인터페이스입니다.

---

### 2. **`CustomNotify` 클래스**

`CustomNotify` 클래스가 기본적으로 export되며, 이 클래스 내부에서 정적 메서드를 사용하여 다양한 알림 유형을 제공합니다.

### **(1) `error` 메서드**

```tsx
static error(text?: string): void {
    Notify.create({
      icon: 'announcement',
      progress: true,
      color: 'brown',
      textColor: 'white',
      classes: 'glossy',
      message: text,
      position: 'center',
      timeout: 2000,
      badgeClass: 'hidden',
    });
}

```

- 에러 알림을 표시합니다.
- 주요 특징:
    - **아이콘**: `announcement`
    - **색상**: 갈색(`brown`), 텍스트 색상은 흰색(`white`)
    - **위치**: 화면 중앙(`center`)
    - **지속 시간**: 2초(`timeout: 2000`)

---

### **(2) `success` 메서드**

```tsx
static success(text?: string): void {
    Notify.create({
      type: 'positive',
      message: text,
      timeout: 700,
      badgeClass: 'hidden',
    });
}

```

- 성공 메시지를 0.7초 동안 표시합니다.
- 주요 특징:
    - **유형**: 긍정적인 메시지(`type: 'positive'`)
    - **지속 시간**: 700밀리초

---

### **(3) `systemError` 메서드**

```tsx
static systemError(text?: string): void {
    Dialog.create({
      dark: true,
      title: '시스템오류',
      message: text,
      persistent: true,
      color: 'orange-14',
    });
}

```

- 시스템 오류 메시지를 다이얼로그로 표시합니다.
- 주요 특징:
    - **배경 라이트 모드**: 어두운 모드(`dark: true`)
    - **색상**: 주황색(`orange-14`)
    - 끄기 버튼이 없으며(Cancel 버튼 포함 가능), **`persistent: true`*로 설정되어 있으면 외부 클릭으로 닫을 수 없습니다.

---

### **(4) `confirm` 메서드**

```tsx
static confirm(title: string, message: string, callback: () => void, cancelCallback?: () => void, opt?: { ok?: QBtnProps; cancel?: QBtnProps }): void {
    Dialog.create({
      dark: true,
      title: title,
      message: message,
      html: true,
      ok: opt?.ok || true,
      cancel: { class: 'btn-dark', ...opt?.cancel },
      persistent: true,
    })
      .onOk(() => {
        callback();
      })
      .onCancel(() => {
        if (cancelCallback) {
          cancelCallback();
        }
      });
}

```

- **사용 목적**: 확인 및 취소 버튼이 있는 팝업을 표시합니다.
- 주요 특징:
    - **`callback`**: 확인 버튼(OK)이 눌릴 때 호출됩니다.
    - **`cancelCallback`**: 취소 버튼(Cancel)이 눌릴 때 호출됩니다.
    - **`opt`** 옵션을 사용하여 버튼 속성을 사용자 정의할 수 있습니다.

---

### **(5) `alert` 메서드**

```tsx
static alert(title: string, message: string, callback?: () => void): void {
    Dialog.create({
      dark: true,
      title: title,
      message: message,
      html: true,
      persistent: true,
    }).onOk(() => {
      if (callback) {
        callback();
      }
    });
}

```

- **사용 목적**: 간단한 알림 팝업을 띄웁니다.
- 주요 특징:
    - OK 버튼이 눌릴 때 선택적으로 **`callback`*을 실행합니다.

---

### 전반적인 특징

- **다양한 알림 유형**: 에러, 성공, 시스템 오류, 확인, 경고 등을 처리합니다.
- **사용성**: 코드 호출을 통해 간단히 복잡한 알림과 다이얼로그를 구현할 수 있습니다.
- **확장성**: 버튼 속성(`QBtnProps`)과 같은 Quasar의 옵션을 활용하여 커스터마이징이 가능합니다.