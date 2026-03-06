-- =============================================================
-- 🔧 기본권한 자동 설정 (Default Privileges)
-- 목적: 새로운 객체 생성 시 동일 권한 자동 부여
-- 작성자: ChatGPT (for JEONG JAEHONG)
-- =============================================================

-- ⚙️ 1. 스키마별 기본권한 설정 (bbpapp이 생성하는 객체 기준)
-- 적용 스키마: public, bio, stdm, dev, tmp
DO $$
DECLARE
    s TEXT;
BEGIN
    FOR s IN SELECT unnest(ARRAY['public','bio','stdm','dev','tmp'])
    LOOP
        -- -----------------------------------------------------
        -- 🧱 테이블: DML 권한 자동 부여
        EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
            GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO bbpapp;
        $f$, s);
        EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
            GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO bbpsvc;
        $f$, s);

        -- -----------------------------------------------------
        -- 🔢 시퀀스: 조회 및 사용 권한 자동 부여
        EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
            GRANT USAGE, SELECT, UPDATE ON SEQUENCES TO bbpapp;
        $f$, s);
        EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
            GRANT USAGE, SELECT ON SEQUENCES TO bbpsvc;
        $f$, s);

        -- -----------------------------------------------------
        -- ⚙️ 함수 및 프로시저: 실행 권한 자동 부여
        EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
            GRANT EXECUTE ON FUNCTIONS TO bbpapp;
        $f$, s);
        EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
            GRANT EXECUTE ON FUNCTIONS TO bbpsvc;
        $f$, s);

        -- -----------------------------------------------------
        -- 🧩 사용자 정의 타입: 사용 권한 자동 부여
        EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
            GRANT USAGE ON TYPES TO bbpapp;
        $f$, s);
        EXECUTE format($f$
            ALTER DEFAULT PRIVILEGES FOR ROLE bbpapp IN SCHEMA %I
            GRANT USAGE ON TYPES TO bbpsvc;
        $f$, s);
    END LOOP;
END$$;

-- =============================================================
-- ⚠️ 참고:
-- 1. 기존 객체에는 영향 없음 (새로 생성되는 객체에만 적용)
-- 2. bbpown은 superuser이므로 별도 설정 불필요
-- 3. 이 스크립트 실행은 superuser(bbpown) 또는 bbpapp 계정에서 수행 가능
-- =============================================================
