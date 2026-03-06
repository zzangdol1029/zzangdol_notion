# 📝 짱돌 노션 위키

> Notion에서 내보낸 문서를 **마크다운(.md) 기반 위키**로 정리한 공간입니다.

---

## 카테고리

| 구분 | 설명 |
|------|------|
| **[AI 학습](pages/ai-learning/INDEX.md)** | AI 기초 교육, 심화과정, 세미나, MLflow/RAG 등 |
| **[BBP](pages/bbp/INDEX.md)** | BBP 프로젝트, 회의록, 분석, 일정 관리 |
| **[대학원](pages/graduate-school/INDEX.md)** | 딥러닝, 패턴인식, 어프렌티스 프로젝트 |
| **[조달청 API](pages/procurement-api-project/INDEX.md)** | 조달청 API 프로젝트 |
| **[제안작업](pages/proposals/INDEX.md)** | 제안 관련 문서 |
| **[역량평가](pages/competency-eval.md)** | 역량평가 관련 |

---

## 주요 문서

- [엔지니어링 위키](pages/engineering-wiki.md)
- [SOL-Meta 포팅](pages/sol-meta-porting.md)
- [검증서버 설치](pages/verification-server-setup.md)
- [AI 관련](pages/ai-related.md)
- [교육 노트](pages/education-notes.md)
- [프로젝트 이슈](pages/project-issues.md)
- [Vibe Coding](pages/vibe-coding.md)

---

## 사용 방법

### 웹으로 보기 (Docsify)

```bash
cd zzangdol_notion
python -m http.server 3000
```

`http://localhost:3000` 에서 접속할 수 있습니다.

### 사이드바 갱신

문서를 추가하거나 삭제한 후 사이드바를 다시 생성하려면:

```bash
python generate_sidebar.py
```

### 마크다운 뷰어로 보기

[Obsidian](https://obsidian.md), [Typora](https://typora.io), [VS Code](https://code.visualstudio.com) 등에서 이 폴더를 열면 링크로 페이지 간 이동이 가능합니다.

### PDF/PPTX 첨부파일

문서 안의 PDF·PPTX 링크는 **절대 경로**(`/pages/.../파일명.pdf`)로 되어 있어, 해당 파일이 저장소의 같은 경로에 있으면 웹에서 다운로드됩니다.  
Notion 내보내기 시 첨부파일이 함께 내려오지 않았다면, 수동으로 해당 폴더에 파일을 넣어 주세요.  
예: `pages/graduate-school/apprentice-project/week1/lec01_Orientation.pdf`
