# 코드 모듈 설명

날짜: 2025년 3월 6일

code module 

- code module에서 get요청을 수신(CommnCodeController)
- code module controller에서 api-base의CommnDetailCodeRepositroySupportImpl의 findAllByCode 호출하여 code값들을 가져옴
- 같은 소스 controller에 CODE_LIST 캐시 비움 로직이 밑에 있음
- api-base의 findAllByCode에서 jpaQueryFactory를 활용하여 코드 값들을 조회해옴(List 형식)

`select com_cd, com_cd_nm, eng_com_cd_nmfrom bio.cs_com_cd_dtl_d         join bio.cs_com_cd_group_m on cs_com_cd_dtl_d.group_cd = cs_com_cd_group_m.group_cdwhere cs_com_cd_dtl_d.use_yn = 'Y'  and cs_com_cd_group_m.use_yn = 'Y'  and cs_com_cd_group_m.group_cd = 'ACS_AUTHRT_CD[value]';`