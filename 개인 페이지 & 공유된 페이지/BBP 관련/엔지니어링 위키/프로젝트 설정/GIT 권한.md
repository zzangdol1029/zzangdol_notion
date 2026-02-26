# GIT 권한

소유자: WANSOO KIM
최종 편집 일시: 2025년 4월 9일 오전 8:59

# Git 권한 구분

BbpDs : 디자인팀

BbpGp : Gims시스템

BbpMp : 통합관리포털

BbpRp : 연구포털

BbpCmn : 공통팀

BbpUp : 사용자포털

# 프로젝트 구분

bbp-cmmn : api-base, codeServer, fileServer, gateWayServer, devSource 등이 있음

bbp-cmmn-front : 공통모듈 dev front, bbp공통 front

### 🔑 권한(Role) 차이 요약

| Role | 코드 Push | 이슈 작성 | PR 작성/리뷰 | 설정 변경 | 권한 관리 |
| --- | --- | --- | --- | --- | --- |
| Guest | ❌ | ✅ | ❌ | ❌ | ❌ |
| Reporter | ❌ | ✅ | ❌ | ❌ | ❌ |
| Planner | ❌ | ✅ | ❌ | ❌ | ❌ |
| Developer | ✅ | ✅ | ✅ | ❌ | ❌ |
| Maintainer | ✅ | ✅ | ✅ | ✅ | 일부 가능 |
| Owner | ✅ | ✅ | ✅ | ✅ | ✅ |

### 📌 역할 설명

- **Guest**
    - 읽기만 가능. 이슈/코멘트는 가능하지만 코드 작업 불가.
- **Reporter**
    - 프로젝트 진행 상황을 확인 가능. Guest보다 더 많은 정보 접근 가능하지만 여전히 수정 불가.
- **Planner** *(일부 플랫폼/조직 한정)*
    - 프로젝트 기획 및 이슈/작업 관리 전용. 코드 변경 없이 관리 역할에 집중.
- **Developer**
    - 코드 push, PR 생성, 브랜치 작업 가능. 개발 실무 담당.
- **Maintainer**
    - Developer 권한 + 리포지토리 관리(브랜치 보호, 머지 승인 등) 가능. 팀 리더/시니어급.
- **Owner**
    - 전체 권한 보유. 리포지토리 설정, 권한 배분 등 모든 관리 가능.