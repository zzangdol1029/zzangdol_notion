# -*- coding: utf-8 -*-
"""
엑셀(.xlsx) 파일을 마크다운(.md) 표로 변환하는 스크립트.
암호 걸린 엑셀은 -p 비밀번호 옵션으로 복호화 후 변환 가능.

사용법:
  pip install openpyxl   # 최초 1회 (암호 해제 시: pip install msoffcrypto-tool)
  python xlsx_to_md.py [엑셀파일경로 또는 폴더경로] [-p 비밀번호]

예:
  python xlsx_to_md.py .../file.xlsx
  python xlsx_to_md.py .../암호걸린파일.xlsx -p rnrqkqlr
  python xlsx_to_md.py pages/bbp/verification-server-setup
"""

import os
import sys
import tempfile

try:
    import openpyxl
except ImportError:
    print("openpyxl이 필요합니다. 설치: pip install openpyxl")
    sys.exit(1)


def sheet_to_md_table(ws):
    """openpyxl Worksheet를 마크다운 표 문자열로 변환."""
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return ""
    # 빈 행 제거 (선택)
    rows = [r for r in rows if any(c is not None and str(c).strip() for c in r)]
    if not rows:
        return ""
    max_cols = max(len(r) for r in rows)
    # 열 개수 맞추기
    normalized = []
    for r in rows:
        row = list(r) if r else []
        row = row + [None] * (max_cols - len(row))
        normalized.append(["" if c is None else str(c).strip() for c in row])
    # 셀 내용에 | 있으면 이스케이프
    def escape(s):
        return s.replace("|", "\\|").replace("\n", " ")
    header = normalized[0]
    sep = "| " + " | ".join("---" for _ in header) + " |"
    lines = [
        "| " + " | ".join(escape(h) for h in header) + " |",
        sep,
    ]
    for row in normalized[1:]:
        lines.append("| " + " | ".join(escape(c) for c in row) + " |")
    return "\n".join(lines)


def load_workbook_with_password(xlsx_path, password=None):
    """암호가 있으면 msoffcrypto로 복호화 후 openpyxl로 로드."""
    xlsx_path = os.path.abspath(xlsx_path)
    try:
        return openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    except Exception as e:
        if password is None:
            raise e
        try:
            import msoffcrypto
        except ImportError:
            print("암호 해제에 msoffcrypto-tool이 필요합니다: pip install msoffcrypto-tool")
            raise e
        with open(xlsx_path, "rb") as enc:
            office = msoffcrypto.OfficeFile(enc)
            office.load_key(password=password)
            with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
                office.decrypt(tmp)
                tmp_path = tmp.name
        try:
            wb = openpyxl.load_workbook(tmp_path, read_only=True, data_only=True)
        finally:
            try:
                os.unlink(tmp_path)
            except Exception:
                pass
        return wb


def xlsx_to_md(xlsx_path, out_dir=None, password=None):
    """엑셀 파일 하나를 읽어 마크다운 파일(들)로 저장."""
    xlsx_path = os.path.abspath(xlsx_path)
    if not os.path.isfile(xlsx_path):
        print("파일 없음:", xlsx_path)
        return
    try:
        wb = load_workbook_with_password(xlsx_path, password=password)
    except Exception as e:
        print("건너뜀 (읽기 실패):", xlsx_path, "-", e)
        return
    base = os.path.splitext(os.path.basename(xlsx_path))[0]
    if out_dir is None:
        out_dir = os.path.dirname(xlsx_path)
    created = []
    for i, ws in enumerate(wb.worksheets):
        md_content = sheet_to_md_table(ws)
        if not md_content.strip():
            continue
        # 시트가 하나면 파일명.md, 여러 개면 파일명_시트명.md
        if len(wb.worksheets) == 1:
            md_name = base + ".md"
        else:
            safe_sheet = "".join(c for c in ws.title if c.isalnum() or c in " _-")
            md_name = f"{base}_{safe_sheet}.md"
        md_path = os.path.join(out_dir, md_name)
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("# " + (ws.title if ws.title else base) + "\n\n")
            f.write(md_content)
            f.write("\n")
        created.append(md_path)
    wb.close()
    for p in created:
        print("생성:", p)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    args = sys.argv[1:]
    password = None
    if "-p" in args:
        i = args.index("-p")
        if i + 1 < len(args):
            password = args[i + 1]
            args = args[:i] + args[i + 2:]
    if not args:
        print("엑셀 파일 또는 폴더 경로를 지정하세요.")
        sys.exit(1)
    path = args[0]
    if not os.path.exists(path):
        print("경로 없음:", path)
        sys.exit(1)
    if os.path.isfile(path):
        if path.lower().endswith(".xlsx"):
            xlsx_to_md(path, password=password)
        else:
            print("엑셀 파일(.xlsx) 경로를 지정하세요.")
    else:
        for root, _, files in os.walk(path):
            for f in files:
                if f.lower().endswith(".xlsx"):
                    xlsx_to_md(os.path.join(root, f), password=password)


if __name__ == "__main__":
    main()
