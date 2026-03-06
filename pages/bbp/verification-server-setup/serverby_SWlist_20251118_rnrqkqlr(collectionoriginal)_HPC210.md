# HPC(210)

| 번호 | 영역 | 업무명 | 호스트명 | SW 정보 |  |  |  |  |  |  |  |  |  | 설치 담당 | 구성 담당 | 비고 |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | 구분 | SW명 | 버전 | 계정 | 그룹 | 설치경로 | 로그경로 | 환경파일 | 사용port | 사용port 용도 |  |  |  |  |  |  |
| 1 | HPC(Slurm) | LDAP #1 | bldp001 | 인증/디렉터리 | OpenLDAP |  |  |  |  |  |  |  |  | 아스카넷 | 펜타시스템 |  |  |  |  |
| 2 | HPC(Slurm) | LDAP #2 | bldp002 | 인증/디렉터리 | OpenLDAP |  |  |  |  |  |  |  |  | 아스카넷 | 펜타시스템 |  |  |  |  |
| 3 | HPC(Slurm) | Slurm Master #1 | bslm001 | 분석SW | Slurm |  |  |  |  |  |  | tcp_6817 tcp_6819 tcp_6820 | SlurmctldPort DbdPort Slurm REST API | 아스카넷 | KOBIC |  |  |  |  |
| 4 | HPC(Slurm) | Slurm Master #2 | bslm002 | 분석SW | Slurm |  |  |  |  |  |  | tcp_6817 tcp_6819 tcp_6820 | SlurmctldPort DbdPort Slurm REST API | 아스카넷 | KOBIC |  |  |  |  |
| 5 | HPC(Slurm) | Slurm Login #1 | bsll001 | 분석SW | Slurm |  |  |  |  |  |  | tcp_60001-63000 | SrunPortRange | 아스카넷 | KOBIC |  |  |  |  |
| 6 | HPC(Slurm) | Slurm Login #2 | bsll002 | 분석SW | Slurm |  |  |  |  |  |  | tcp_60001-63000 | SrunPortRange | 아스카넷 | KOBIC |  |  |  |  |
| 7 | HPC(Slurm) | Slurm Login #3 | bsll003 | 분석SW | Slurm |  |  |  |  |  |  | tcp_60001-63000 | SrunPortRange | 아스카넷 | KOBIC |  |  |  |  |
| 8 | HPC(Slurm) | Slurm Login #4 | bsll004 | 분석SW | Slurm |  |  |  |  |  |  | tcp_60001-63000 | SrunPortRange | 아스카넷 | KOBIC |  |  |  |  |
| 9 | HPC(Slurm) | Slurm Node #1 | bsln001 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
|  |  |  |  | 분석SW | conda |  |  |  | /app/conda |  |  |  |  | 인실리코젠 | 인실리코젠 | 알파테스트용 분석도구 |  |  |  |
|  |  |  |  | 분석SW | plink |  |  |  | /app/conda/env/plink |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |
|  |  |  |  | 분석SW | snpeff |  |  |  | /app/conda/env/snpeff |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |
|  |  |  |  | 분석SW | snpsift |  |  |  | /app/conda/env/snpsift |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |
|  |  |  |  | 분석SW | vep |  |  |  | /app/conda/env/vep |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |
|  |  |  |  | 분석SW | gatk |  |  |  | /app/conda/env/gatk |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |
|  |  |  |  | 분석SW | bcftools |  |  |  | /app/conda/env/bcftools |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |
|  |  |  |  | 분석SW | vcftools |  |  |  | /app/conda/env/vcftools |  |  |  |  | 인실리코젠 | 인실리코젠 |  |  |  |  |
| 10 | HPC(Slurm) | Slurm Node #2 | bsln002 | 분석SW | Slurm |  |  |  |  |  |  | tcp_6818 | SlurmdPort | 아스카넷 | KOBIC |  |  |  |  |
| 11 | HPC(Slurm) | Slurm Node #3 | bsln003 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 12 | HPC(Slurm) | Slurm Node #4 | bsln004 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 13 | HPC(Slurm) | Slurm Node #5 | bsln005 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 14 | HPC(Slurm) | Slurm Node #6 | bsln006 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 15 | HPC(Slurm) | Slurm Node #7 | bsln007 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 16 | HPC(Slurm) | Slurm Node #8 | bsln008 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 17 | HPC(Slurm) | Slurm Node #9 | bsln009 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 18 | HPC(Slurm) | Slurm Node #10 | bsln010 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 19 | HPC(Slurm) | Slurm Node #11 | bsln011 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 20 | HPC(Slurm) | Slurm Node #12 | bsln012 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 21 | HPC(Slurm) | Slurm Node #13 | bsln013 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 22 | HPC(Slurm) | Slurm Node #14 | bsln014 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 23 | HPC(Slurm) | Slurm Node #15 | bsln015 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 24 | HPC(Slurm) | Slurm Node #16 | bsln016 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 25 | HPC(Slurm) | Slurm Node #17 | bsln017 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 26 | HPC(Slurm) | Slurm Node #18 | bsln018 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 27 | HPC(Slurm) | Slurm Node #19 | bsln019 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 28 | HPC(Slurm) | Slurm Node #20 | bsln020 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 29 | HPC(Slurm) | Slurm Node #21 | bsln021 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 30 | HPC(Slurm) | Slurm Node #22 | bsln022 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 31 | HPC(Slurm) | Slurm Node #23 | bsln023 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 32 | HPC(Slurm) | Slurm Node #24 | bsln024 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 33 | HPC(Spark) | Slurm Node #25 | bsln025 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 34 | HPC(Spark) | Slurm Node #26 | bsln026 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 35 | HPC(Spark) | Slurm Node #27 | bsln027 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 36 | HPC(Spark) | Slurm Node #28 | bsln028 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 37 | HPC(Spark) | Slurm Node #29 | bsln029 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 38 | HPC(Spark) | Slurm Node #30 | bsln030 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 39 | HPC(Spark) | Slurm Node #31 | bsln031 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 40 | HPC(Spark) | Slurm Node #32 | bsln032 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 41 | HPC(Spark) | Slurm Node #33 | bsln033 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 42 | HPC(Spark) | Slurm Node #34 | bsln034 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 43 | HPC(Spark) | Slurm Node(GPU) #1 | bslg001 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 44 | HPC(Spark) | Slurm Node(GPU) #2 | bslg002 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 45 | HPC(Spark) | Slurm Node(GPU) #3 | bslg003 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 46 | HPC(Spark) | Slurm Node(GPU) #4 | bslg004 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 47 | HPC(Spark) | Slurm Node(GPU) #5 | bslg005 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 48 | HPC(Spark) | Slurm Node(GPU) #6 | bslg006 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 49 | HPC(Spark) | Slurm Node(GPU) #7 | bslg007 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 50 | HPC(Spark) | Slurm Node(GPU) #8 | bslg008 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 51 | HPC(Spark) | Slurm Node(GPU) #9 | bslg009 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 52 | HPC(Spark) | Slurm Node(GPU) #10 | bslg010 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 53 | HPC(Spark) | Slurm Node(GPU) #11 | bslg011 | 분석SW | Slurm |  |  |  |  |  |  |  |  | 아스카넷 | KOBIC |  |  |  |  |
| 54 | HPC(Spark) | Spark Master #1 | bspm001 | 빅데이터SW | Apache Spark |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |
| 55 | HPC(Spark) | Spark Master #2 | bspm002 | 빅데이터SW | Apache Spark |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |
| 56 | HPC(Spark) | Spark Worker #1 | bspn001 | 빅데이터SW | Apache Spark |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |
| 57 | HPC(Spark) | Spark Worker #2 | bspn002 | 빅데이터SW | Apache Spark |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |
| 58 | HPC(Spark) | Spark Worker #3 | bspn003 | 빅데이터SW | Apache Spark |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |
| 59 | HPC(Spark) | Spark Worker #4 | bspn004 | 빅데이터SW | Apache Spark |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |
| 60 | HPC(Spark) | Spark Worker #5 | bspn005 | 빅데이터SW | Apache Spark |  |  |  |  |  |  |  |  | 펜타시스템 | 펜타시스템 |  |  |  |  |
