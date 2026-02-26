#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Notion 내보내기 폴더를 위키 형태의 인덱스로 변환합니다.
생성: WIKI_INDEX.md (전체 목차), 각 폴더별 INDEX.md (해당 폴더 목차)
"""

import os
import unicodedata
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
BASE = "개인 페이지 & 공유된 페이지"
MAX_DEPTH = 8  # 최대 표시 깊이


def url_path(path: Path) -> str:
    """상대 경로를 마크다운 링크용으로 인코딩"""
    rel = path.relative_to(ROOT).as_posix()
    return quote(rel, safe="/")


def first_heading(md_path: Path) -> str:
    """md 파일의 첫 번째 # 헤딩을 읽어 제목으로 사용"""
    try:
        with open(md_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if line.startswith("#"):
                    return line.lstrip("#").strip() or md_path.stem
    except Exception:
        pass
    return md_path.stem


def collect_tree(dir_path: Path, depth: int) -> list:
    """디렉터리 트리와 .md 파일 목록 수집"""
    items = []
    if depth > MAX_DEPTH:
        return items
    try:
        entries = sorted(dir_path.iterdir(), key=lambda x: (not x.is_dir(), x.name))
    except PermissionError:
        return items
    for entry in entries:
        if entry.name.startswith(".") or entry.name in ("index.html", "WIKI_INDEX.md", "README.md", "generate_wiki_index.py"):
            continue
        if entry.is_dir():
            sub = collect_tree(entry, depth + 1)
            md_in_dir = [e for e in entry.iterdir() if e.suffix == ".md"]
            if sub or md_in_dir:
                items.append(("dir", entry, sub, md_in_dir))
        elif entry.suffix == ".md":
            items.append(("file", entry, None, None))
    return items


def render_section(items: list, base_path: Path, indent: int) -> list:
    """한 섹션의 마크다운 목차 라인 생성"""
    lines = []
    for item in items:
        if item[0] == "file":
            md_path = item[1]
            title = first_heading(md_path)
            link = url_path(md_path)
            lines.append("  " * indent + f"- [{title}]({link})")
        else:
            dir_path, sub_items, md_list = item[1], item[2], item[3]
            dir_name = dir_path.name
            for md_path in md_list:
                title = first_heading(md_path)
                link = url_path(md_path)
                lines.append("  " * indent + f"- [{title}]({link})")
            if sub_items:
                lines.append("  " * indent + f"- **{dir_name}**")
                lines.extend(render_section(sub_items, dir_path, indent + 1))
    return lines


def write_folder_index(dir_path: Path, items: list) -> None:
    """해당 폴더에 INDEX.md 작성 (직속 .md + 하위 폴더명·직속 md만)"""
    lines = [f"# {dir_path.name}\n", f"경로: `{dir_path.relative_to(ROOT)}`\n"]
    for item in items:
        if item[0] == "file":
            md_path = item[1]
            title = first_heading(md_path)
            rel = md_path.relative_to(dir_path)
            link = quote(rel.as_posix(), safe="/")
            lines.append(f"- [{title}]({link})")
        else:
            dir_path_child, md_list = item[1], item[3]
            lines.append(f"\n### {dir_path_child.name}")
            for md_path in md_list:
                title = first_heading(md_path)
                rel = md_path.relative_to(dir_path)
                link = quote(rel.as_posix(), safe="/")
                lines.append(f"- [{title}]({link})")
    index_path = dir_path / "INDEX.md"
    index_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  작성: {index_path.relative_to(ROOT)}")


def main():
    base_dir = ROOT / BASE
    if not base_dir.is_dir():
        print(f"'{BASE}' 폴더를 찾을 수 없습니다.")
        return
    os.chdir(ROOT)
    items = collect_tree(base_dir, 0)
    # 메인 WIKI_INDEX.md
    lines = [
        "# 위키 목차",
        "",
        "Notion에서 내보낸 문서를 위키 형태로 정리한 목차입니다.",
        "",
        "## 개인 페이지 & 공유된 페이지",
        "",
    ]
    lines.extend(render_section(items, base_dir, 0))
    wiki_path = ROOT / "WIKI_INDEX.md"
    wiki_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"작성: {wiki_path.name}")
    # 주요 폴더별 INDEX.md (1단계만, 수동 작성 폴더 제외)
    manual_index_dirs = {"BBP 관련", "AI 학습", "대학원"}
    for item in items:
        if item[0] == "dir":
            if unicodedata.normalize('NFC', item[1].name) in manual_index_dirs:
                print(f"  건너뜀 (수동 작성): {item[1].name}/INDEX.md")
                continue
            write_folder_index(item[1], item[2] or [])


if __name__ == "__main__":
    main()
