# 취약점 점검 도구

소유자: WANSOO KIM
최종 편집 일시: 2025년 5월 28일 오후 5:26

### ✅ 1. **정적 분석 도구 (SAST)**

| 도구 | 언어 | 특징 |
| --- | --- | --- |
| **PMD, Checkstyle** | Java | 코드 품질 + 일부 보안 |
| **FindSecBugs** | Java | SpotBugs 플러그인으로 보안 취약점 분석 |
| **SonarQube** | 다국어 | 정적 분석+보안 점검 통합 |
| **Fortify, Coverity** | 상용 | 기업용 고정도 SAST 분석 |
| **Semgrep** | 다국어 | 빠르고 가벼운 정적 분석 (YAML 기반 룰 지원) |

 FindSecBugs +**SonarQube** 설정

[Java 프로젝트]
└─ Gradle/Maven
└─ SpotBugs 플러그인
└─ FindSecBugs (보안 ruleset 추가)
└─ SonarScanner
└─ SonarQube 서버로 전송