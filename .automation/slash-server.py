"""
Mattermost 슬래시 커맨드 서버
==============================
Mattermost에서 /project 명령어로 프로젝트 현황을 조회할 수 있습니다.

사용법:
    python slash-server.py                # 기본 포트 5000
    python slash-server.py --port 8080    # 포트 변경

Mattermost 슬래시 커맨드 등록:
    명령어: project
    요청 URL: http://내PC아이피:5000/slash
    요청 방식: POST

지원 명령어:
    /project status    → 전체 현황 요약
    /project deadline  → 마감 임박 항목
    /project sprint    → 현재 스프린트 보드
    /project search 키워드 → 항목 검색
    /project help      → 도움말
"""

import os
import re
import sys
import json
import argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from pathlib import Path
from datetime import datetime

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent

sys.path.insert(0, str(SCRIPT_DIR))
from notify import (
    parse_frontmatter, scan_all_items, check_deadlines, check_sprint_status,
    format_deadline_message, format_digest_message,
    STATUS_EMOJI, PRIORITY_EMOJI,
)


def cmd_status() -> str:
    items = scan_all_items(str(PROJECT_ROOT))
    sprint = check_sprint_status(str(PROJECT_ROOT))

    active = [i for i in items if i.get("status") not in ("done", "cancelled", "backlog")]
    done = [i for i in items if i.get("status") == "done"]

    lines = [f"📊 **프로젝트 현황** — {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"]

    if sprint.get("title"):
        lines.append(f"**스프린트**: {sprint.get('title', '')}")
        lines.append(f"**목표**: {sprint.get('goal', '')}")
        tp = sprint.get("total-points", "0")
        cp = sprint.get("completed-points", "0")
        lines.append(f"**포인트**: {cp} / {tp}\n")

    status_count = {}
    for item in items:
        s = item.get("status", "backlog")
        status_count[s] = status_count.get(s, 0) + 1

    lines.append("**상태별 현황**")
    for s in ["in-progress", "review", "todo", "blocked", "backlog", "done", "cancelled"]:
        cnt = status_count.get(s, 0)
        if cnt > 0:
            emoji = STATUS_EMOJI.get(s, "")
            lines.append(f"  {emoji} {s}: {cnt}건")
    lines.append("")

    if active:
        lines.append("**진행 중인 항목**")
        for item in active:
            se = STATUS_EMOJI.get(item.get("status", ""), "")
            pe = PRIORITY_EMOJI.get(item.get("priority", ""), "")
            lines.append(
                f"  {se} **{item.get('id')}** {item.get('title')} "
                f"→ {item.get('assignee', '미배정')} {pe}"
            )

    return "\n".join(lines)


def cmd_deadline() -> str:
    items = scan_all_items(str(PROJECT_ROOT))
    deadline_items = check_deadlines(items, 7)
    message = format_deadline_message(deadline_items)
    return message if message else "✅ 7일 이내 마감 예정인 항목이 없습니다."


def cmd_sprint() -> str:
    sprint = check_sprint_status(str(PROJECT_ROOT))
    if not sprint.get("title"):
        return "ℹ️ 현재 활성 스프린트가 없습니다."

    lines = [f"🏃 **{sprint.get('title', '')}**"]
    lines.append(f"**기간**: {sprint.get('start-date', '')} ~ {sprint.get('end-date', '')}")
    lines.append(f"**목표**: {sprint.get('goal', '')}")
    tp = sprint.get("total-points", "0")
    cp = sprint.get("completed-points", "0")
    lines.append(f"**포인트**: {cp} / {tp}\n")

    items = scan_all_items(str(PROJECT_ROOT))
    sprint_id = sprint.get("id", "")
    sprint_items = [i for i in items if i.get("sprint") == sprint_id]

    for status_label, status_key in [("🟡 진행중", "in-progress"), ("🔵 리뷰", "review"),
                                      ("🔴 할일", "todo"), ("🟢 완료", "done")]:
        group = [i for i in sprint_items if i.get("status") == status_key]
        if group:
            lines.append(f"**{status_label}** ({len(group)}건)")
            for item in group:
                lines.append(f"  • **{item.get('id')}** {item.get('title')} → {item.get('assignee', '미배정')}")
            lines.append("")

    if not sprint_items:
        lines.append("_(스프린트에 배정된 항목이 없습니다)_")

    return "\n".join(lines)


def cmd_search(keyword: str) -> str:
    if not keyword:
        return "사용법: `/project search 키워드`"

    items = scan_all_items(str(PROJECT_ROOT))
    keyword_lower = keyword.lower()

    results = []
    for item in items:
        searchable = f"{item.get('id', '')} {item.get('title', '')} {item.get('assignee', '')} {' '.join(item.get('labels', []))}".lower()
        if keyword_lower in searchable:
            results.append(item)

    if not results:
        return f"🔍 `{keyword}`에 대한 검색 결과가 없습니다."

    lines = [f"🔍 **검색 결과** — `{keyword}` ({len(results)}건)\n"]
    for item in results:
        se = STATUS_EMOJI.get(item.get("status", ""), "")
        lines.append(
            f"  {se} **{item.get('id')}** {item.get('title')} "
            f"[{item.get('status', '')}] → {item.get('assignee', '미배정')}"
        )

    return "\n".join(lines)


def cmd_help() -> str:
    return (
        "📋 **프로젝트 관리 봇 명령어**\n\n"
        "| 명령어 | 설명 |\n"
        "|--------|------|\n"
        "| `/project status` | 전체 현황 요약 |\n"
        "| `/project deadline` | 마감 임박 항목 (7일 이내) |\n"
        "| `/project sprint` | 현재 스프린트 보드 |\n"
        "| `/project search 키워드` | 항목 검색 (ID, 제목, 담당자, 라벨) |\n"
        "| `/project help` | 이 도움말 |\n"
    )


COMMANDS = {
    "status": cmd_status,
    "deadline": cmd_deadline,
    "sprint": cmd_sprint,
    "help": cmd_help,
}


class SlashHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode("utf-8")
        params = parse_qs(body)

        text = params.get("text", [""])[0].strip()
        parts = text.split(None, 1)
        command = parts[0].lower() if parts else "help"
        args = parts[1] if len(parts) > 1 else ""

        user = params.get("user_name", ["?"])[0]
        print(f"  📥 @{user}: /project {text}")

        if command == "search":
            response_text = cmd_search(args)
        elif command in COMMANDS:
            response_text = COMMANDS[command]()
        else:
            response_text = f"❓ 알 수 없는 명령: `{command}`\n\n{cmd_help()}"

        response = json.dumps({
            "response_type": "in_channel",
            "text": response_text,
        }, ensure_ascii=False)

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(response.encode("utf-8"))

    def log_message(self, format, *args):
        pass


def main():
    parser = argparse.ArgumentParser(description="Mattermost 슬래시 커맨드 서버")
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument("--host", default="0.0.0.0")
    args = parser.parse_args()

    server = HTTPServer((args.host, args.port), SlashHandler)
    print("=" * 50)
    print("📋 Mattermost 슬래시 커맨드 서버")
    print(f"   주소: http://0.0.0.0:{args.port}/slash")
    print(f"   프로젝트: {PROJECT_ROOT}")
    print("=" * 50)
    print("Ctrl+C로 종료\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 서버를 종료합니다.")
        server.server_close()


if __name__ == "__main__":
    main()
