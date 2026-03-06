# Sheet1

|  |  |  |  | GITLAB 계정정책 |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | 그룹 구분 | 역할 (직책) | GitLab 역할 | 핵심 역할 (업무) | 권한 범위 | 구분 |
|  |  |  |  | BbpSystemAdmin | 시스템 관리자 | Admin (System) | GitLab 서버 전체 관리, 모든 프로젝트/사용자 접근, 설정 | GitLab 인스턴스 전체 | 공통 |
|  |  |  |  | BbpAdmin | 그룹 관리자 | Owner (Group) | 그룹 생성/소유, 프로젝트 생성, 그룹/프로젝트 멤버 권한 부여 | 최상위 그룹 (e.g., 'Bbp' 그룹) | kisti |
|  |  |  |  | BbpPL | PL | Maintainer (Project) | 코드 리뷰(MR 승인), main/develop 브랜치 병합, 프로젝트 설정 | 담당 프로젝트 | 각 포털pl |
|  |  |  |  | BbpDev | 개발자 | Developer (Project) | 기능 브랜치 생성, 코드 Push, MR 생성 | 담당 프로젝트 | 각 포털 개발자 |
|  |  |  |  | BbpQa | QA | Reporter (Project) | 소스코드 Read, 이슈 리포팅 및 관리 | 전사 또는 담당 프로젝트 | PMO, QA |
|  |  |  |  | Jenkins 계정정책 |  |  |  |  |  |
|  |  |  |  | 역할 (그룹명) | 직책 (예시) | Jenkins 역할 유형 | 핵심 권한 (Jenkins 권한) | 핵심 역할 (주요 업무) | 권한 범위 |
|  |  |  |  | 관리자 | Jenkins 담당자, IT 인프라팀 | Global Role | Administer (모든 권한) | • Jenkins 시스템 전체 관리 (보안, 플러그인, 계정) • GitLab 연동, 자동 CI/CD 파이프라인 구성 및 관리 | Jenkins 인스턴스 전체 |
|  |  |  |  | 배포자 | 운영팀, PL, (또는 QA팀) | Item Role (또-는 Folder Role) | Job/Read, Job/Build | • 사전에 정의된 배포 Job을 수동으로 실행 • (중요) Job 설정 및 스크립트 수정 불가 | 배포용 Job 또는 특정 폴더 |
