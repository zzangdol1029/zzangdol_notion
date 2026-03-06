# 데이터 이관

—Dump export

bio에서 덤프

export PG_BIN=/usr/lib/postgresql/17/bin
export SRC_HOST=127.0.0.1
export SRC_PORT=15432
export SRC_DB=kistibbpd
export SRC_USER=bbpown
export DST_HOST=127.0.0.1
export DST_PORT=15432
export DST_DB=solmetad
export DST_USER=soldba
export STAMP=$(date +%Y%m%d%H%M)
export DUMP=/mnt/c/Users/USER/Desktop/kistibbpd_full_202510271502.backup
export TOC=/tmp/toc_full.list

solmeta에서 덤프

export PG_BIN=/usr/lib/postgresql/17/bin
export SRC_HOST=127.0.0.1
export SRC_PORT=15432
export SRC_DB=solmetad
export SRC_USER=soldba
export DST_HOST=127.0.0.1
export DST_PORT=15432
export DST_DB=solmetad
export DST_USER=soldba
export STAMP=$(date +%Y%m%d%H%M)
export DUMP=/mnt/c/Users/USER/Desktop/kistibbpd_full_${STAMP}.backup
export TOC=/tmp/toc_full.list

$PG_BIN/pg_dump -h 127.0.0.1 -p 15432 -U $SRC_USER -d $SRC_DB -Fc --no-owner --no-privileges --schema=stdm -f "$DUMP”

/usr/lib/postgresql/17/bin/pg_dump -h $SRC_HOST -p $SRC_PORT -U $SRC_USER -d $SRC_DB -Fc --no-owner --no-privileges --schema=stdm -f "$DUMP”

—Dump import

export PG_BIN=/usr/lib/postgresql/17/bin
export SRC_HOST=127.0.0.1
export SRC_PORT=15432
export SRC_DB=kistibbpd
export SRC_USER=bbpown
export DST_HOST=127.0.0.1
export DST_PORT=15432
export DST_DB=solmetad
export DST_USER=soldba
export STAMP=$(date +%Y%m%d%H%M)
export DUMP=/mnt/c/Users/USER/Desktop/kistibbpd_full_202510271502.backup
export TOC=/tmp/toc_full.list

—환경부

export PG_BIN=/usr/lib/postgresql/17/bin
export SRC_HOST=127.0.0.1
export SRC_PORT=15432
export SRC_DB=solmetad
export SRC_USER=soldba
export DST_HOST=127.0.0.1
export DST_PORT=15432
export DST_DB=solmetad
export DST_USER=soldba
export STAMP=$(date +%Y%m%d%H%M)
export DUMP=/home/sol/kistibbpd_full_202510300907.backup
export TOC=/tmp/toc_full.list

$PG_BIN/pg_restore -h $DST_HOST -p $DST_PORT -U $DST_USER -d $DST_DB -j1 -v -e --no-owner --role=$DST_USER --schema=stdm --no-tablespaces "$DUMP”