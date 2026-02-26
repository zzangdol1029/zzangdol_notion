#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Notion 내보내기 파일명에서 붙은 고유 ID(24~32자 hex)를 제거합니다.
- 파일명 변경: "제목 23ae5fc43e2080xxx.md" → "제목.md"
- md, html 내부 링크/경로 참조 자동 수정
"""

import re
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Notion ID 패턴: 공백 + 20~32자 hex (파일명 끝)
ID_PATTERN = re.compile(r' ([a-f0-9]{20,32})(\.[a-zA-Z0-9]+)$')
# 링크/본문 내 참조용 (문자열 중간에서도 매칭)
REF_PATTERN = re.compile(r' ([a-f0-9]{20,32})(\.[a-zA-Z0-9]+)')
REF_PATTERN_ENCODED = re.compile(r'%20([a-f0-9]{20,32})(\.[a-zA-Z0-9]+)')


def should_skip(path: Path) -> bool:
    """스크립트/특수 파일 제외"""
    skip_names = {'remove_notion_ids.py', 'generate_wiki_index.py', '.git'}
    return path.name in skip_names or '.git' in path.parts


def get_files_to_rename() -> list[tuple[Path, Path]]:
    """ID가 붙은 파일의 (현재경로, 새경로) 목록 (깊은 경로 우선)"""
    renames = []
    for root, dirs, files in os.walk(ROOT, topdown=False):
        if '.git' in Path(root).parts:
            continue
        for f in files:
            path = Path(root) / f
            if should_skip(path):
                continue
            m = ID_PATTERN.search(f)
            if m:
                new_name = ID_PATTERN.sub(r'\2', f)  # " hexid.ext" → ".ext" (공백+hex 제거)
                new_name = re.sub(r'\s+\.', '.', new_name)  # 확장자 앞 공백 제거 (예: "기능 .md" → "기능.md")
                new_path = path.parent / new_name
                if new_path != path:
                    renames.append((path, new_path))
    return renames


def rename_files(renames: list[tuple[Path, Path]], dry_run: bool = False) -> None:
    """파일명 변경 (동일 디렉토리 내 중복 시 (1), (2) 등 붙임)"""
    by_dir = {}
    for old_p, new_p in renames:
        d = old_p.parent
        if d not in by_dir:
            by_dir[d] = []
        by_dir[d].append((old_p, new_p))

    for d, pairs in by_dir.items():
        # 동일 새 이름 중복 시 (1), (2) 붙이기
        seen = {}
        resolved = []
        for old_p, new_p in pairs:
            stem, ext = new_p.stem, new_p.suffix
            base = new_p.name
            if base in seen:
                n = 1
                while new_p.name in seen:
                    n += 1
                    new_p = d / f"{stem} ({n}){ext}"
            seen[new_p.name] = True
            resolved.append((old_p, new_p))

        for old_p, new_p in resolved:
            if old_p == new_p:
                continue
            if new_p.exists() and new_p != old_p:
                print(f"  경고: 대상 존재, 건너뜀: {old_p.relative_to(ROOT)}")
                continue
            if not dry_run:
                old_p.rename(new_p)
            print(f"  {old_p.name} → {new_p.name}")


def update_file_references(dry_run: bool = False) -> int:
    """md, html 파일 내 ID 패턴 제거 (링크/경로 수정)"""
    count = 0
    for root, dirs, files in os.walk(ROOT, topdown=False):
        if '.git' in Path(root).parts:
            continue
        for f in files:
            if f.startswith('.'):
                continue
            path = Path(root) / f
            if path.suffix not in ('.md', '.html'):
                continue
            try:
                text = path.read_text(encoding='utf-8', errors='ignore')
            except Exception:
                continue
            orig = text
            # 공백 + hex + .ext → .ext (공백+hex 제거)
            text = REF_PATTERN.sub(r'\2', text)
            # %20 + hex + .ext
            text = REF_PATTERN_ENCODED.sub(r'\2', text)
            if text != orig:
                if not dry_run:
                    path.write_text(text, encoding='utf-8')
                count += 1
                print(f"  참조 수정: {path.relative_to(ROOT)}")
    return count


def main():
    import sys
    dry = '--dry-run' in sys.argv
    if dry:
        print("[DRY RUN] 실제 변경 없이 시뮬레이션합니다.\n")

    print("1. ID가 붙은 파일 검색 중...")
    renames = get_files_to_rename()
    print(f"   {len(renames)}개 파일 발견\n")

    if renames:
        print("2. 파일명 변경 중...")
        rename_files(renames, dry_run=dry)

    print("\n3. md/html 내 링크 참조 수정 중...")
    n = update_file_references(dry_run=dry)
    print(f"   {n}개 파일 수정됨")

    if dry:
        print("\n[DRY RUN] 실제 변경 없이 완료. 적용하려면 --dry-run 없이 실행하세요.")


if __name__ == "__main__":
    main()
