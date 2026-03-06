# 면담질의 자료 (김의연)

---

> **SFR-010  마이페이지 통합 관리 기능 개발**

○ 통합 관리 기능
> 
> - 데이터 활용 승인을 득한 연구과제 별 페이지 뷰
> - 연구과제별 참여연구자 및 연구포탈 계정 관리
> - 비밀번호관리 및 관련 인증 체계
> - 연구포탈(VDI)의 계산 자원 뷰 (1일 기준 업데이트)
> - 각 마이페이지, 연구과제별 성과관리 기능 지원
> - 전체 연구자의 성과 관리 지원 기능 (관리자 통계용)

<aside>
💡

### Q : 연구과제 별 페이지 뷰 확인

</aside>

C: 

A: 

연구과제는 IRIS와 NTIS에 별개이며 분양데이터와 함께 연구계획서를 작성하여 신청한다. 연구계획서와 분양데이터에 대한 처리는 모두 참여자관리 포털에서 진행하며, 관리자 포털에선 처리하는 부분이 없다.

연구과제를 등록한 사람이 PI가 되며, PI가 연구 참여자를 추가한다.

NTIS 과제 페이지

![image.png](interview-materials-kimuiyeon/image.png)

![image.png](interview-materials-kimuiyeon/image%201.png)

![image.png](interview-materials-kimuiyeon/image%202.png)

![image.png](interview-materials-kimuiyeon/image%203.png)

A: 

<aside>
💡

### Q : 연구포털 계정에 대한 정의

</aside>

C: 연구포털 계정은 VDI 계정이 아니고 연구포털 계정이 따로 있는 건지, 사용자 포털과 연구포털 계정을 동일한 것으로 가져가는 지, 별개로 가져가는지 정의가 필요함.

A:

<aside>
💡

### Q : 비밀번호 관리 관련 인증 체계의 의미

</aside>

C: CODA에선 독특하게 이메일 또는 휴대전화 인증을 통해 비밀번호가 작성되는 방식을 채택 중임.

A:

<aside>
💡

### Q : VDI계정 신청 및 VDI 자원 신청, 계산자원뷰 활용

</aside>

C: 

A:

<aside>
💡

### Q : 성과 관리의 기준 확인

</aside>

C: 국가과제에 대한 성과관리는 SIMS를 통해 성과에 대한 등록을 하는 것으로 알고 있습니다. 

연구과제의 기준에 따라 달라 지겠지만, 내부적 연구과제의 성과(분양 활용 성과 등)를 의미하는 건가요?

A:

**연구과제 관련 참고 질문**

BBP에서 연구 과제가 의미하는 기준은 국가 R&D 과제만 해당되나요? 아니면 내부적(예 : 병원 내부적 연구)으로 진행되는 연구들을 포함하나요? 

![image.png](interview-materials-kimuiyeon/image%204.png)

Y. 국가 R&D를 포함한다 인 경우

과제 및 성과 입력은 IRIS와 NTIS 모두 SIMS 시스템을 이용하는 것으로 보았는데, BBP도 SIMS시스템과 연계를 하는 것이 맞나요?

SIMS 시스템 연계를 위한 협상이 필요.

NTIS

과제검색 서비스, 성과검색 서비스 API를 이용하기 위한 협상이 필요.

→ SIMS 시스템은 권한이 있는 아이디만 접속해볼 수 있음. 들어가서 확인해보진 못했음.

참고 NTIS API

![NTIS OPEN API : [https://www.ntis.go.kr/rndopen/api/mng/apiDetail.do](https://www.ntis.go.kr/rndopen/api/mng/apiDetail.do)](%EB%A9%B4%EB%8B%B4%EC%A7%88%EC%9D%98%20%EC%9E%90%EB%A3%8C%20(%EA%B9%80%EC%9D%98%EC%97%B0)/image%205.png)

NTIS OPEN API : [https://www.ntis.go.kr/rndopen/api/mng/apiDetail.do](https://www.ntis.go.kr/rndopen/api/mng/apiDetail.do)

IRIS에서 현재 제공하고 있는 API는 국가연구자번호 조회 만 있는 것으로 알고 있습니다.

국가 연구과제 검색 서비스 API를 검색해본 결과, NTIS에서 제공하는 과제검색 서비스가 있는 것으로 확인했습니다.  연구과제 검색 API메뉴얼에는 메타정보(과제명, 과제 고유번호, 연구책임자 등)만을 제공하고 있어 메타정보 이외의 상세 정보는 NTIS의 과제 상세 페이지 링크를 통해 확인하도록 제공하라고  되어 있습니다.

![과제검색API 제공정보](interview-materials-kimuiyeon/image%206.png)

과제검색API 제공정보

~~~~**Q1-2 연구 성과 관리의 정의**
: IRIS와 연계하여 연구과제를 이용할 경우, 성과 중복입력을 방지하기 위해서 연구성과도 함께 연계될 필요가 있음. 이 부분에 대한 연계 계획

Y. 연구 성과 등록은 IRIS에 가서 직접 등록해야 한다.

N.연구 성과 등록하는 모든 화면을 제공 해주어야 한다.

![IRIS 사업 기대 효과 캡쳐 : [https://www.iris.go.kr/contents/retrieveBsnsExpeEfctInfoView.do](https://www.iris.go.kr/contents/retrieveBsnsExpeEfctInfoView.do) ](%EB%A9%B4%EB%8B%B4%EC%A7%88%EC%9D%98%20%EC%9E%90%EB%A3%8C%20(%EA%B9%80%EC%9D%98%EC%97%B0)/image%207.png)

IRIS 사업 기대 효과 캡쳐 : [https://www.iris.go.kr/contents/retrieveBsnsExpeEfctInfoView.do](https://www.iris.go.kr/contents/retrieveBsnsExpeEfctInfoView.do) 

![NTIS 성과 검색 서비스 : [https://www.ntis.go.kr/rndopen/api/mng/apiDetail.do](https://www.ntis.go.kr/rndopen/api/mng/apiDetail.do)](%EB%A9%B4%EB%8B%B4%EC%A7%88%EC%9D%98%20%EC%9E%90%EB%A3%8C%20(%EA%B9%80%EC%9D%98%EC%97%B0)/image%208.png)

NTIS 성과 검색 서비스 : [https://www.ntis.go.kr/rndopen/api/mng/apiDetail.do](https://www.ntis.go.kr/rndopen/api/mng/apiDetail.do)

![image.png](interview-materials-kimuiyeon/image%209.png)

<aside>
💡

### Q : 전체 연구자의 성과 관리 지원 기능(관리자 통계용) 설명

</aside>

C: 전체 연구자에 대한 성과 관리 지원 기능은 BBP에서 올해 성과 등록을 얼마나 했는지 등의 내용을 통계적으로 보여주기 위한 기능을 의미하는 건가요 ? 아니면 연구자가 성과 등록시 필요한 가이드를 말하는 건가요?

내용에 대한 설명이 필요합니다.

A:

---

> **SFR-011  데이터 반입/반출 시스템 구축 및 관리 기능 개발**
> 
> 
> ○ 데이터 반입/반출 관련 기능 개발 및 관리 기능
> 
> - 연구 포탈 VDI연계를 통한 외부데이터 반입/반출 시스템
> - 대규모 데이터 반입, 반출관련 고속 파일 전송 시스템 관리 및 개발
> - 연구 포탈 내부 활동에 따른 분석 파일의 반출, 분석을 위한 외부 파일의 반입은 ‘승인’절차 이후 진행됨
> - 데이터 반입/반출의 내용은 각 과제별로 관리, 모니터링 되어야 함
> - 데이터 반입/반출 승인 주체는 관리자, 요청 주체는 승인연구자 임
> - 반입 데이터의 바이러스, 해킹코드 등 유해성 검사 자동화 방안 추가 제시 가능
> 
> ○ 사용자 데이터를 분석 플랫폼으로 전송하는 기능 개발
> 
> - 사용자가 연구 진행 상 필요한 자신의 데이터를 플랫폼에 전송 하여 국바빅 데이터와 함께 사용할 수 있도록 데이터 전송 기능 개발

<aside>
💡

### Q : 반입/반출 시스템 구축

</aside>

FTP 클라이언트 구현에 필요한 핵심 라이브러리와 도구 : apache commons net 라이브러리

이 라이브러리는 FTP연결 및 파일 전송과 관련된 다양한 기능을 제공. 자바 환경에서 쉽게 통합될 수 있음.

Tus Protocol

https://jaimemin.tistory.com/2194

![image.png](interview-materials-kimuiyeon/image%2010.png)

<aside>
💡

### Q :  반입/반출 자료에 대한 구체적 정의(CSV, 프로그램, FASTQ, VCF)

</aside>

C: 반입되는 항목에는 연구 데이터, 연구에 필요한 프로그램 등 다양한 종류가 있을 것으로 예상되는데, 구체적으로 어떤 종류의 항목들이 반입 되나요? 반출의 경우도 어떤 종류의 자료나 데이터가 반출될 수 있는지 궁금합니다. 

A: 

<aside>
💡

### Q : 반입/반출에 대한 보안 규정 및 관리 프로세스

</aside>

(예 :반출 신청 없이 스크린샷 또는 사진촬영 후 데이터 전송)

C: Genomics England의 Airlock에서는 아래와 같은 내용으로 보안에 대한 규정이 있는 것으로 보았습니다. 혹시 BBP에도 아래와 같은 규정이 있을까요?

A: 

![image.png](interview-materials-kimuiyeon/image%2011.png)

참고 : GENOMICS ENGLAND AIRLOCK : [https://re-docs.genomicsengland.co.uk/airlock_tool/](https://re-docs.genomicsengland.co.uk/airlock_tool/)

<aside>
💡

### Q: 반입/반출에 대한 관리 프로세스

</aside>

C: 반입/반출 요청 시 관리자의 승인으로 반입/반출이 이루어 지는데, 반입/반출을 승인하는 관리자는 어떤 정보(예 : 첨부 파일 확인 및 이용 목적 확인)를 확인하여 요청을 처리를 하는 지 궁금합니다.

A: 

---

> **SFR-012  마이페이지 메시징 시스템 구축 및 관리 기능 개발**
> 
> 
> ○ 양방향 메세징 기능
> 
> - 양방향 소통 (연구자-연구자, 관리자-연구자)을 통한 질의 응답 및 기술관련 연구지원
> - 마이페이지 기능으로 구현되도록 구현
> - 각 주요 공지사항을 관리자가 메세징 기능을 통해 전달 되도록 구현
> - 새로운 메시지에 대한 이메일 알람 기능구현

UK BIOBANK 메세지 기능

https://youtu.be/bf8jhAFizkA?si=0B05k__H0FM-irrY

<aside>
💡

### Q : 관리자와 연구자간 메시징 활용 사례 설명

</aside>

C: 연구자가 메세지를 보내는 경우는 기술 지원, 연구 관련 문의, 공지사항 전달 등 용도(문의 유형)에 따라 메세지를 보낼 수 있을 것으로 생각하는데, 용도에 대한 기준이 있나요?

문의 유형을 기준으로 관리자가 배정되어 관리할 수 있는 구조가 되도록 해야함.

A:

![image.png](interview-materials-kimuiyeon/image%2012.png)

<aside>
💡

### Q : 대상 구분을 통한 메시징 가능여부 확인

</aside>

C: 각 주요 공지사항을 관리자가 메세징 기능을 통해 전달하도록 하는데, 연구자와 관리자 이 외 사용자 포털 이용자는 메세징 이용이 불가능하다면 이외의 이용자들은 공지사항을 직접 확인 해야하는 건가요?

아니면 연구자에게만 보낼 메세지에 대한 공지를 말하는 건가요?

A:

<aside>
💡

### Q : KISTI 시스템에서 공통으로 사용하는 메일서버 유무

</aside>

C: KISTI 시스템에서 공통으로 사용하는 메일서버가 있나요?

A: