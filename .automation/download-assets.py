"""
Docsify 오프라인 에셋 다운로드 스크립트
========================================
인터넷이 되는 PC에서 실행하여 Docsify 관련 파일을 로컬로 다운로드합니다.
다운로드한 파일을 폐쇄망 환경으로 복사하면 오프라인에서 웹을 띄울 수 있습니다.

사용법:
    python download-assets.py
"""

import os
import sys
from pathlib import Path
from urllib.request import urlretrieve

# Windows 콘솔 UTF-8
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets" / "vendor"

FILES = {
    "css": {
        "theme-simple.css": "https://cdn.jsdelivr.net/npm/docsify-themeable@0/dist/css/theme-simple.css",
    },
    "js": {
        "docsify.min.js": "https://cdn.jsdelivr.net/npm/docsify@4/lib/docsify.min.js",
        "search.min.js": "https://cdn.jsdelivr.net/npm/docsify@4/lib/plugins/search.min.js",
        "docsify-copy-code.min.js": "https://cdn.jsdelivr.net/npm/docsify-copy-code@2/dist/docsify-copy-code.min.js",
        "docsify-pagination.min.js": "https://cdn.jsdelivr.net/npm/docsify-pagination@2/dist/docsify-pagination.min.js",
        "docsify-tabs.min.js": "https://cdn.jsdelivr.net/npm/docsify-tabs@1/dist/docsify-tabs.min.js",
        "docsify-front-matter.min.js": "https://cdn.jsdelivr.net/npm/docsify@4/lib/plugins/front-matter.min.js",
        "prism-json.min.js": "https://cdn.jsdelivr.net/npm/prismjs@1/components/prism-json.min.js",
        "prism-bash.min.js": "https://cdn.jsdelivr.net/npm/prismjs@1/components/prism-bash.min.js",
        "prism-sql.min.js": "https://cdn.jsdelivr.net/npm/prismjs@1/components/prism-sql.min.js",
        "prism-yaml.min.js": "https://cdn.jsdelivr.net/npm/prismjs@1/components/prism-yaml.min.js",
        "prism-typescript.min.js": "https://cdn.jsdelivr.net/npm/prismjs@1/components/prism-typescript.min.js",
        "prism-markdown.min.js": "https://cdn.jsdelivr.net/npm/prismjs@1/components/prism-markdown.min.js",
    },
}


def main():
    for subdir, files in FILES.items():
        target_dir = ASSETS_DIR / subdir
        target_dir.mkdir(parents=True, exist_ok=True)

        for filename, url in files.items():
            target_path = target_dir / filename
            if target_path.exists():
                print(f"  [건너뜀] {filename} (이미 존재)")
                continue

            print(f"  다운로드: {filename}")
            try:
                urlretrieve(url, str(target_path))
                size_kb = target_path.stat().st_size / 1024
                print(f"    [OK] 완료 ({size_kb:.1f} KB)")
            except Exception as e:
                print(f"    [FAIL] 실패: {e}")
                sys.exit(1)

    print(f"\n[OK] 모든 파일이 {ASSETS_DIR} 에 저장되었습니다.")
    print("이 폴더를 폐쇄망 환경으로 복사하세요.")


if __name__ == "__main__":
    main()
