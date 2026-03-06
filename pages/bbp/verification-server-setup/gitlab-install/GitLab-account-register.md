# GitLab 계정 등록

**GITLAB관리자계정 로그인** 

192.168.0.75:8082
zzangdol / Cloud12#$

192.168.0.23:8082로 gitlab 웹에서 **Access Token 발급** 

상단 우측 프로필(아이콘/사진) 클릭 → Preferences(설정) 진입

왼쪽 메뉴에서 [Access Tokens] 또는 [Personal Access Tokens] 선택

Add new token 

- [ ]  api  체크 
Grants complete read/write access to the API, including all groups and projects, the container registry, the dependency proxy, and the package registry.

create token

**터미널에서 curl로 사용자 목록 API 요청 ⇒user.json형태로 저장**

```jsx
curl --header "PRIVATE-TOKEN: # 웹에서 만든 토큰값" "[http://192.168.0.23:8082/api/v4/users?per_page=100](http://192.168.0.23:8082/api/v4/users?per_page=100)" > users.json
```

json ⇒ csv로 변경

GitLab api로 넣을수 없는 설정들이 있어서 .json파일을 .csv 파일로 변경하면서 최대한 간단한 값만 넣었음

- simpleUser.csv
    
    id,username,name,state,web_url,bio,organization,job_title,email,theme_id,color_scheme_id,projects_limit,can_create_group,commit_email,is_admin,namespace_id,password
    37,sol20,이종현,active,[http://192.168.0.23:8082/sol20,,,,jhlee92@solideos.com,3,1,100000,true,jhlee92@solideos.com,false,71,Cloud12#$](http://192.168.0.23:8082/sol20,,,,jhlee92@solideos.com,3,1,100000,true,jhlee92@solideos.com,false,71,Cloud12#$)
    36,insil08,오세용,active,[http://192.168.0.23:8082/insil08,,,,syoh@insilicogen.com,3,1,100000,false,syoh@insilicogen.com,false,68,Cloud12#$](http://192.168.0.23:8082/insil08,,,,syoh@insilicogen.com,3,1,100000,false,syoh@insilicogen.com,false,68,Cloud12#$)
    35,insil07,백승덕,active,[http://192.168.0.23:8082/insil07,,,,sdbaek@insilicogen.com,3,1,100000,false,sdbaek@insilicogen.com,false,67,Cloud12#$](http://192.168.0.23:8082/insil07,,,,sdbaek@insilicogen.com,3,1,100000,false,sdbaek@insilicogen.com,false,67,Cloud12#$)
    34,insil06,배현태,active,[http://192.168.0.23:8082/insil06,,,,htbae@insilicogen.com,3,1,100000,false,htbae@insilicogen.com,false,66,Cloud12#$](http://192.168.0.23:8082/insil06,,,,htbae@insilicogen.com,3,1,100000,false,htbae@insilicogen.com,false,66,Cloud12#$)
    33,penta05,김기태,active,[http://192.168.0.23:8082/penta05,,,,ktkim1201@penta.co.kr,3,1,100000,false,ktkim1201@penta.co.kr,false,63,Cloud12#$](http://192.168.0.23:8082/penta05,,,,ktkim1201@penta.co.kr,3,1,100000,false,ktkim1201@penta.co.kr,false,63,Cloud12#$)
    32,pmo02,유흥종(PMO),active,[http://192.168.0.23:8082/pmo02,,KITC,이사,gogossoo@nate.com,3,1,100000,true,gogossoo@nate.com,false,60,Cloud12#$](http://192.168.0.23:8082/pmo02,,KITC,%EC%9D%B4%EC%82%AC,gogossoo@nate.com,3,1,100000,true,gogossoo@nate.com,false,60,Cloud12#$)
    31,pmo01,김장군,active,[http://192.168.0.23:8082/pmo01,,,,gogossoo@naver.com,3,1,100000,true,gogossoo@naver.com,false,59,Cloud12#$](http://192.168.0.23:8082/pmo01,,,,gogossoo@naver.com,3,1,100000,true,gogossoo@naver.com,false,59,Cloud12#$)
    30,penta06,유창우,active,[http://192.168.0.23:8082/penta06,,,,ycw7701@naver.com,3,1,100000,true,ycw7701@naver.com,false,58,Cloud12#$](http://192.168.0.23:8082/penta06,,,,ycw7701@naver.com,3,1,100000,true,ycw7701@naver.com,false,58,Cloud12#$)
    29,penta09,차문원,active,[http://192.168.0.23:8082/penta09,,,,munwon92@gmail.com,3,1,100000,true,munwon92@gmail.com,false,57,Cloud12#$](http://192.168.0.23:8082/penta09,,,,munwon92@gmail.com,3,1,100000,true,munwon92@gmail.com,false,57,Cloud12#$)
    28,penta10,강재영,active,[http://192.168.0.23:8082/penta10,,,,wodud6967@gmail.com,3,1,100000,true,wodud6967@gmail.com,false,56,Cloud12#$](http://192.168.0.23:8082/penta10,,,,wodud6967@gmail.com,3,1,100000,true,wodud6967@gmail.com,false,56,Cloud12#$)
    27,penta08,김성우,active,[http://192.168.0.23:8082/penta08,,,,ghkfzha1@gmail.com,3,1,100000,true,ghkfzha1@gmail.com,false,55,Cloud12#$](http://192.168.0.23:8082/penta08,,,,ghkfzha1@gmail.com,3,1,100000,true,ghkfzha1@gmail.com,false,55,Cloud12#$)
    26,dsahn,안대성,active,[http://192.168.0.23:8082/dsahn,,,,qpdlqm2001@gmail.com,3,1,100000,true,qpdlqm2001@gmail.com,false,43,Cloud12#$](http://192.168.0.23:8082/dsahn,,,,qpdlqm2001@gmail.com,3,1,100000,true,qpdlqm2001@gmail.com,false,43,Cloud12#$)
    25,hjkim,김효준,active,[http://192.168.0.23:8082/hjkim,,,,ky183cm@naver.com,3,1,100000,true,ky183cm@naver.com,false,42,Cloud12#$](http://192.168.0.23:8082/hjkim,,,,ky183cm@naver.com,3,1,100000,true,ky183cm@naver.com,false,42,Cloud12#$)
    24,sjkim,김성진,active,[http://192.168.0.23:8082/sjkim,,,,sj.kim@insilicogen.com,3,1,100000,true,sj.kim@insilicogen.com,false,41,Cloud12#$](http://192.168.0.23:8082/sjkim,,,,sj.kim@insilicogen.com,3,1,100000,true,sj.kim@insilicogen.com,false,41,Cloud12#$)
    23,srkim,김소라,active,[http://192.168.0.23:8082/srkim,,,,srkim@insilicogen.com,3,1,100000,true,srkim@insilicogen.com,false,40,Cloud12#$](http://192.168.0.23:8082/srkim,,,,srkim@insilicogen.com,3,1,100000,true,srkim@insilicogen.com,false,40,Cloud12#$)
    22,swpark,박서우,active,[http://192.168.0.23:8082/swpark,,,,swpark@insilicogen.com,3,1,100000,true,swpark@insilicogen.com,false,39,Cloud12#$](http://192.168.0.23:8082/swpark,,,,swpark@insilicogen.com,3,1,100000,true,swpark@insilicogen.com,false,39,Cloud12#$)
    21,kylee,이규열,active,[http://192.168.0.23:8082/kylee,,,,kylee@insilicogen.com,3,1,100000,true,kylee@insilicogen.com,false,38,Cloud12#$](http://192.168.0.23:8082/kylee,,,,kylee@insilicogen.com,3,1,100000,true,kylee@insilicogen.com,false,38,Cloud12#$)
    20,sol13,안주현,active,[http://192.168.0.23:8082/sol13,,,,ioi1021@solideos.com,3,1,100000,true,ioi1021@solideos.com,false,37,Cloud12#$](http://192.168.0.23:8082/sol13,,,,ioi1021@solideos.com,3,1,100000,true,ioi1021@solideos.com,false,37,Cloud12#$)
    19,sol12,김지애,active,[http://192.168.0.23:8082/sol12,,,,jajauu03@solideos.com,3,1,100000,true,jajauu03@solideos.com,false,36,Cloud12#$](http://192.168.0.23:8082/sol12,,,,jajauu03@solideos.com,3,1,100000,true,jajauu03@solideos.com,false,36,Cloud12#$)
    18,zzangdol1029,김완수,active,[http://192.168.0.23:8082/zzangdol1029,,,,zzangdol1029@gmail.com,3,1,100000,true,zzangdol1029@gmail.com,false,35,Cloud12#$](http://192.168.0.23:8082/zzangdol1029,,,,zzangdol1029@gmail.com,3,1,100000,true,zzangdol1029@gmail.com,false,35,Cloud12#$)
    16,sol08,이지영,active,[http://192.168.0.23:8082/sol08,,,,jylee12@solideos.com,3,1,100000,true,jylee12@solideos.com,false,33,Cloud12#$](http://192.168.0.23:8082/sol08,,,,jylee12@solideos.com,3,1,100000,true,jylee12@solideos.com,false,33,Cloud12#$)
    15,sol16,김두현,active,[http://192.168.0.23:8082/sol16,,,,dhkim1090@naver.com,3,1,100000,true,dhkim1090@naver.com,false,32,Cloud12#$](http://192.168.0.23:8082/sol16,,,,dhkim1090@naver.com,3,1,100000,true,dhkim1090@naver.com,false,32,Cloud12#$)
    14,sol11,우덕성,active,[http://192.168.0.23:8082/sol11,,,,wds0119@solideos.com,3,1,100000,true,wds0119@solideos.com,false,31,Cloud12#$](http://192.168.0.23:8082/sol11,,,,wds0119@solideos.com,3,1,100000,true,wds0119@solideos.com,false,31,Cloud12#$)
    13,solideoslji,이제인,active,[http://192.168.0.23:8082/solideoslji,,,,greeeen11@solideos.com,3,1,100000,true,greeeen11@solideos.com,true,29,Cloud12#$](http://192.168.0.23:8082/solideoslji,,,,greeeen11@solideos.com,3,1,100000,true,greeeen11@solideos.com,true,29,Cloud12#$)
    11,zzangdol,KimWanSoo,active,[http://192.168.0.23:8082/zzangdol,,,,zzangdol@solideos.com,3,1,100000,true,zzangdol@solideos.com,true,17,Cloud12#$](http://192.168.0.23:8082/zzangdol,,,,zzangdol@solideos.com,3,1,100000,true,zzangdol@solideos.com,true,17,Cloud12#$)
    10,sol07,김은수,active,[http://192.168.0.23:8082/sol07,,,,kes218@solideos.com,3,1,100000,true,kes218@solideos.com,false,16,Cloud12#$](http://192.168.0.23:8082/sol07,,,,kes218@solideos.com,3,1,100000,true,kes218@solideos.com,false,16,Cloud12#$)
    9,sol05,홍성하,active,[http://192.168.0.23:8082/sol05,,,,tjdgkwy95@solideos.com,3,1,100000,true,tjdgkwy95@solideos.com,false,15,Cloud12#$](http://192.168.0.23:8082/sol05,,,,tjdgkwy95@solideos.com,3,1,100000,true,tjdgkwy95@solideos.com,false,15,Cloud12#$)
    7,keyit,kimeuiyeon,active,[http://192.168.0.23:8082/keyit,,,,keyit@solideos.com,3,1,100000,true,keyit@solideos.com,true,13,Cloud12#$](http://192.168.0.23:8082/keyit,,,,keyit@solideos.com,3,1,100000,true,keyit@solideos.com,true,13,Cloud12#$)
    4,ghost,Ghost User,active,[http://192.168.0.23:8082/ghost,"This](http://192.168.0.23:8082/ghost,%22This) is a ""Ghost User"", created to hold all issues authored by users that have since been deleted. This user cannot be [removed.",,,ghost@example.com](mailto:removed.%22,,,ghost@example.com)[,3,1,100000,true,ghost@example.com](mailto:,3,1,100000,true,ghost@example.com),false,10,Cloud12#$
    1,kistibbp,kistibbp,active,[http://192.168.0.23:8082/kistibbp,,,,gitlab_admin_3fcc81@example.com,3,1,100000,true,gitlab_admin_3fcc81@example.com,true,1,Cloud12#$](http://192.168.0.23:8082/kistibbp,,,,gitlab_admin_3fcc81@example.com,3,1,100000,true,gitlab_admin_3fcc81@example.com,true,1,Cloud12#$)
    

파일 업로드가 잠겨서 text 올림 (lock계정, bot계정 지움)

**GITLAB관리자계정 로그인** 

192.168.0.75:8082
zzangdol / Cloud12#$

192.168.0.75:8082로 gitlab 웹에서 **Access Token 발급** 

상단 우측 프로필(아이콘/사진) 클릭 → Preferences(설정) 진입

왼쪽 메뉴에서 [Access Tokens] 또는 [Personal Access Tokens] 선택

Add new token 

- [ ]  api  체크 
Grants complete read/write access to the API, including all groups and projects, the container registry, the dependency proxy, and the package registry.

create token

**userTest.csv 파일 업로드 및 업로드**

`scp -P 22 "C:\Users\USER\Downloads\userTest.csv" [root@192.168.0.75](mailto:root@192.168.0.75):/root`

쉘스크립트 생성

`vi /root/add_gitlab_users.sh`

```powershell
#!/bin/bash    

GITLAB_API='http://localhost:8082/api/v4/users'
TOKEN='glpat-Z6Z9TFpZSWFNvca6XX-n7W86MQp1OjUH.01.0w16badrr' # 웹에서 만든 토큰
CSV='/root/simpleUser.csv'

tail -n +2 "$CSV" | while IFS=',' read \
  id username name state weburl bio organization jobtitle email themeid colorschemeid projectslimit cancreategroup commitemail isadmin namespaceid password
do
  curl --request POST \
    --header "PRIVATE-TOKEN: $TOKEN" \
    --data "username=$username" \
    --data "name=$name" \
    --data "bio=$bio" \
    --data "organization=$organization" \
    --data "email=$email" \
    --data "is_admin=$isadmin" \
    --data "password=$password" \
    "$GITLAB_API"
  sleep 1
done

```

5.실행권한 부여

`chmod +x /root/add_gitlab_users.sh`

6.사용자 로그 등록 실행

`bash /root/add_gitlab_users.sh`