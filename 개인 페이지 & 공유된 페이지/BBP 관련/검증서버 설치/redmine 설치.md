# redmine 설치

실행 : su - kistibbp

cd /app/redmine/redmine-5.1.3

RAILS_ENV=production bundle exec rails server &

1. ⚙️ 코어 라이브러리 및 컴파일러 (기초)

| **순서** | **패키지 이름** | **설치 명령 (예시)** | **비고** |
| --- | --- | --- | --- |
| **1-1** | `libgcc`, `libstdc++`, `libgomp` | `sudo rpm -ivh libgcc-*.rpm libstdc++-*.rpm libgomp-*.rpm` | GCC 컴파일러의 런타임 라이브러리 |
| **1-2** | `cpp` | `sudo rpm -ivh cpp-*.rpm` | C 전처리기 |
| **1-3** | `gcc` | `sudo rpm -ivh gcc-*.rpm` | 기본 C 컴파일러 |
| **1-4** | `gcc-c++`, `libstdc++-devel`, `gcc-gdb-plugin`, `gcc-plugin-annobin` | `sudo rpm -ivh gcc-c++-*.rpm libstdc++-devel-*.rpm gcc-gdb-plugin-*.rpm gcc-plugin-annobin-*.rpm` | C++ 컴파일러 및 개발 도구 |
| **1-5** | `expat-devel` | `sudo rpm -ivh expat-devel-*.rpm` | XML 파서 개발 파일 |

2. 📚 일반 라이브러리 및 개발 파일

| **순서** | **패키지 이름** | **설치 명령 (예시)** | **비고** |
| --- | --- | --- | --- |
| **2-1** | `libxml2`, `python3-libxml2` | `sudo rpm -ivh libxml2-*.rpm python3-libxml2-*.rpm` | XML 파싱 라이브러리 (기본) |
| **2-2** | `libxml2-devel` | `sudo rpm -ivh libxml2-devel-*.rpm` | Ruby Gem 빌드에 필요 |
| **2-3** | `cyrus-sasl-devel`, `openldap-devel` | `sudo rpm -ivh cyrus-sasl-devel-*.rpm openldap-devel-*.rpm` | LDAP/SASL 인증 개발 파일 |
| **2-4** | `libcurl`, `libcurl-devel` | `sudo rpm -ivh libcurl-*.rpm libcurl-devel-*.rpm` | 네트워크 통신 라이브러리 |
| **2-5** | `libwmf-lite`, `ilmbase`, `OpenEXR-libs`, `LibRaw`, `libraqm` | `sudo rpm -ivh libwmf-lite-*.rpm ilmbase-*.rpm OpenEXR-libs-*.rpm LibRaw-*.rpm libraqm-*.rpm` | 이미지/미디어 관련 라이브러리 |
| **2-6** | `ImageMagick-libs`, `ImageMagick`, `ImageMagick-devel` | `sudo rpm -ivh ImageMagick-libs-*.rpm ImageMagick-*.rpm ImageMagick-devel-*.rpm` | 이미지 처리 도구 |

3. 🌐 Apache (HTTPD) 관련 파일

| **순서** | **패키지 이름** | **설치 명령 (예시)** | **비고** |
| --- | --- | --- | --- |
| **3-1** | `apr`, `apr-util` | `sudo rpm -ivh apr-*.rpm apr-util-*.rpm` | Apache Portable Runtime 라이브러리 |
| **3-2** | `apr-util-bdb`, `apr-util-openssl` | `sudo rpm -ivh apr-util-bdb-*.rpm apr-util-openssl-*.rpm` | APR 유틸리티 모듈 |
| **3-3** | `apr-devel`, `apr-util-devel`, `libdb-devel` | `sudo rpm -ivh apr-devel-*.rpm apr-util-devel-*.rpm libdb-devel-*.rpm` | APR 개발 파일 |
| **3-4** | `httpd-filesystem`, `httpd-tools` | `sudo rpm -ivh httpd-filesystem-*.rpm httpd-tools-*.rpm` | HTTPD 기본 디렉토리 및 유틸리티 |
| **3-5** | `httpd` | `sudo rpm -ivh httpd-*.rpm` | Apache 웹 서버 |
| **3-6** | `mod_http2`, `httpd-devel`, `rocky-logos-httpd` | `sudo rpm -ivh mod_http2-*.rpm httpd-devel-*.rpm rocky-logos-httpd-*.rpm` | HTTPD 모듈 및 개발 파일 |
| **3-7** | `cmake-filesystem` | `sudo rpm -ivh cmake-filesystem-*.rpm` | CMake 파일시스템 (일반 유틸리티) |

4. 💎 Ruby 및 Gem 관련 파일

| **순서** | **패키지 이름** | **설치 명령 (예시)** | **비고** |
| --- | --- | --- | --- |
| **4-1** | `ruby-libs` | `sudo rpm -ivh ruby-libs-*.rpm` | Ruby 코어 라이브러리 |
| **4-2** | `ruby` | `sudo rpm -ivh ruby-*.rpm` | Ruby 인터프리터 본체 |
| **4-3** | `ruby-irb` | `sudo rpm -ivh ruby-irb-*.rpm` | Ruby 대화형 셸 |
| **4-4** | `rubygems` | `sudo rpm -ivh rubygems-*.rpm` | Gem 관리 도구 |
| **4-5** | `ruby-devel` | `sudo rpm -ivh ruby-devel-*.rpm` | Ruby Gem 빌드에 필수 |
| **4-6** | 나머지 `rubygem-*` 파일들 | `sudo rpm -ivh rubygem-bigdecimal-*.rpm rubygem-io-console-*.rpm rubygem-openssl-*.rpm rubygem-json-*.rpm rubygem-psych-*.rpm rubygem-rdoc-*.rpm rubygem-did_you_mean-*.rpm` | 기본 Gem 라이브러리들 |