# 화면개발 정리

1. 약관 동의

개인정보역략평가(4월)

1.  회원가입
- M 테이블(성, 이름, 아이디, 이메일, 국가연구자번호) 저장 로직
- D 테이블(비밀번호) : 비밀번호 **암호화** ⇒ user_d 테이블에 저장 , 암호화에 대한 로직(아래코드)
비밀번호 동일 입력 확인
- 아이디 중복 검사  ⇒ 작성한  아이디 중복확인 로직
- 이메일 인증 ⇒ 해당 이메일로 인증번호전송 유효한지 확인 
시간 확인 
- 인증번호 전송 후 5분 시간
- 5분이 지나면 “인증번호 전송 버튼을 다시 눌러 입력해주세요”
- 국가연구자번호 조회 ⇒ API 연계(미정)
- 

```java
암호화 코드 예
public class SHA256Util {
    public static String encrypt(String rawPassword) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] hash = md.digest(rawPassword.getBytes(StandardCharsets.UTF_8));
            StringBuilder sb = new StringBuilder();
            for (byte b : hash) {
                sb.append(String.format("%02x", b));
            }
            return sb.toString();
        } catch (NoSuchAlgorithmException e) {
            throw new RuntimeException(e);
        }
    }
}
```

** 가입 완료시 백단

⇒ 회원정보 insert  → 일반 사용자 권한 insert → (option : 연구자 권한 insert) [기관, 일반 동일]

1. 아이디 찾기
- **이름, 이메일 입력** ⇒ 아이디 값 표시 (비식별화 해야하는지 확인)
1. 아이디찾기 결과 조회
- 이름, 이메일 입력 ⇒ **아이디 값 표시 (비식별화 해야하는지 확인)**
1. 비밀번호 찾기 
- 아이디, 이메일 입력
- 이메일 인증 ⇒ 해당 이메일로 인증번호전소 유효한지 확인 
시간 확인 
- 인증번호 전송 후 5분 시간
- 5분이 지나면 “인증번호 전송 버튼을 다시 눌러 입력해주세요”
1. 비밀번호 재설정 : 화면은 2가지 경우에 사용하는 화면  
7-1) 비밀번호 분실 
로그인 > 비밀번호 찾기 = (이메일 인증) > 비밀번호 재설정
7-2) 비밀번호를 분실하지 않았지만 비밀번호를 변경하는 경우 
회원정보수정 클릭 > 비밀번호 확인 > 회원정보 조회/수정 >  비밀번호 재설정
- 이메일 인증 ⇒ 해당 이메일로 인증번호전송 유효한지 확인 
시간 확인 
- 인증번호 전송 후 5분 시간
- 5분이 지나면 “인증번호 전송 버튼을 다시 눌러 입력해주세요”

대전제 : 한 사용자는 한 기관만 가질수 있다.

** 권한신청 버튼을 누르기전에 소속기관을 필수 입력하도록 유효성 검증을 한다

레디스 = syscd 들어