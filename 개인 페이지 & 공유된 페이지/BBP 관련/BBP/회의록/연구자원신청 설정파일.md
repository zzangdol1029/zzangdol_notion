# 연구자원신청 설정파일

생성자: WANSOO KIM
최종 편집자: WANSOO KIM
회의일: 2024년 12월 5일

목적: 온프레미스 클라우드 시스템(쿠버네티스 기반)에서 연구 환경 가상 서버 생성을 위한 아이디어 공유와 파생 과업에 따른 포털별 업무 분장

담당 포털 표기:

#- 사용자 포털 (UP)
#- 통합관리 포털 (MP)
#- 연구 포털 (RP)

개정 이력

#- d0.1(2024-12-05): 최초 아이디어 공유 및 문서 작성

virtualServer:
id: "virtual-server-001" # 가상 서버 ID [담당: MP]
projectId: "project-2024-01" # 연구 과제 ID [담당: UP]
participants: #참여 연구원 정보 [담당: UP]
principalInvestigator: # PI 정보
id: "pi_user01" # PI 계정 ID
researcherids: # PI 아닌 연구자 계정 ID
- "researcher01"
- "researcher02"
computeResources: # 가상 서버 컴퓨팅 자원 [담당: UP]
vCPUs: 8 # 할당된 vCPU 수
memory: "32GB" # 메모리 크기
storage: # 스토리지 정보
quota: "500GB" # 사용자 스토리지 쿼터
path: "/mnt" # 사용자 스토리지 파일 경로
usagePeriod: # 사용 기간 [담당: UP]
startDate: "2024-12-05" # 시작 날짜
endDate: "2025-01-05"# 종료 날짜
dataManagementPolicy: # 데이터 관리 정책
retentionDate: "2025-07-04" # 사용 기간 종료 후 데이터 보존 날짜
backupFrequency: "weekly" # 데이터 백업 주기 (예: daily, weekly, monthly)
backupLocation: "/backups/vintual-server-001" # 데이터 백업 위치
allocatedData: # 분양 승인 데이터 [담당: MP]
clinicalGenomicInfoFile: "/data/clinical-genomic-info.csv" # 임상-유전체 연계정보 파일
genomicDatapath: "/virtual-server-001/data/genomic-dataset" # 유전체 데이터 접근 경로
clinicalDatapath: "/vintual-server-001/data/clinical-dataset"# 임상 데이터 접근 경로
transferstorage: # 반입/반출용 스토리지 경로 [담당: UP, MP]
importPath: "/virtual-server-001/transfer/incoming"
exportPath: "/virtual-server-001/transfer/outgoing"
references: # 참조 데이터베이스 경로
databases: #변경 가능 (미정) [담당: RP,UP]
- "/data/genome_db/hg19.fasta"
- "/data/genome_db/dbSnp.vcf.gz"
- "/data/genome_db/20241120_Clinvar.vcf.gz"
searchEnginePreprocessing: # 검색엔진 데이터 전처리 스크립트 목록과 작업 상태 값 저장 log 파일 [담당: RP, MP]
scripts:
genomicPreprocessing:
path: "/scripts/preprocess/genomic-preprocessing.sh"
statusLog: "/scripts/preprocess/log/virtual-server-001_genomic-preprocessing.log"
clinicalPreprocessing:
path: "/scripts/preprocess/clinical-preprocessing.sh"
statusLog: "/scripts/preprocess/log/virtual-server-001_clinical-preprocessing.log"
presearchPortalTools: #연구 포털 제공 도구 정보 (도구 변경 가능) [담당: RP]
tools: # 가상 서버 구성 방법 확인 [담당: MP]
- name: "JupyterNotebook"
version: "3.4.2"
Config: "/RP/SW/configs/jupyter.yml"
- name: "RStudio"
version: "2024.09.1-394"
Config: "/RP/SW/configs/RStudio.yml"
- name: "WEBTerminal"
version: "1.7.7"
Config: "/RP/SW/configs/WEBTerminal.yml"
- name: "GenomeBrowser"
version: "1.2.1"
Config: "/RP/SW/configs/genomebrowser.yml"
- name: "CohortBrowser"
version: "2.5.3"
Config: "/RP/SW/configs/cohortbrowser.yml"
logging: # 가상 서버 로그 [담당: MP]
path: "/RP/vs/logs/virtual-server-001.log"
auditing: # 가상 서버 감사 [담당: UP or MP]
path: "/RP/vs/audit/virtual-server-001.audit"
watchdog: #워치독 설정 [담당: MP]
path: "/RP/vs/watchdog/virtual-server-001.watch"