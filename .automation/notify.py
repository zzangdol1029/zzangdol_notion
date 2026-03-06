"""
프로젝트 문서 알림 시스템
=========================
Markdown frontmatter를 파싱하여 Mattermost/Slack/Teams 등으로 알림을 보냅니다.
폐쇄망 환경(GitLab) 대응 — 외부 의존성 없음 (Python 표준 라이브러리만 사용)

사용법:
    python notify.py --mode changed  --webhook-url <URL>
    python notify.py --mode deadline --webhook-url <URL> --days 3
    python notify.py --mode digest   --webhook-url <URL>
    python notify.py --mode digest   --webhook-url <URL> --platform mattermost

지원 플랫폼: mattermost, slack, teams, discord, custom(JSON POST)
"""

import os
import re
import sys
import json
import argparse
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError


def parse_frontmatter(filepath: str) -> dict:
    """YAML frontmatter를 파싱하여 dict로 반환"""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
    except (IOError, UnicodeDecodeError):
        return {}

    match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return {}

    fm = {}
    for line in match.group(1).split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if value.startswith("[") and value.endswith("]"):
                value = [v.strip().strip('"').strip("'") for v in value[1:-1].split(",") if v.strip()]
            fm[key] = value
    fm["_filepath"] = filepath
    return fm


def get_changed_files() -> list[str]:
    """최근 커밋에서 변경된 .md 파일 목록"""
    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", "HEAD~1", "HEAD"],
            capture_output=True, text=True, cwd=get_project_root()
        )
        return [f for f in result.stdout.strip().split("\n") if f.endswith(".md") and f]
    except Exception:
        return []


def get_project_root() -> str:
    """project-docs 루트 경로 반환"""
    script_dir = Path(__file__).resolve().parent
    return str(script_dir.parent)


def scan_all_items(root: str) -> list[dict]:
    """backlog/ 하위의 모든 항목을 스캔"""
    items = []
    backlog_dir = os.path.join(root, "backlog")
    if not os.path.exists(backlog_dir):
        return items

    for dirpath, _, filenames in os.walk(backlog_dir):
        for filename in filenames:
            if filename.endswith(".md") and not filename.startswith("_"):
                filepath = os.path.join(dirpath, filename)
                fm = parse_frontmatter(filepath)
                if fm.get("id"):
                    items.append(fm)
    return items


def check_deadlines(items: list[dict], days: int) -> list[dict]:
    """마감일이 N일 이내인 항목 필터링"""
    today = datetime.now().date()
    deadline_items = []

    for item in items:
        due = item.get("due", "")
        status = item.get("status", "")
        if not due or status in ("done", "cancelled"):
            continue

        try:
            due_date = datetime.strptime(due, "%Y-%m-%d").date()
            remaining = (due_date - today).days
            if remaining <= days:
                item["_remaining_days"] = remaining
                deadline_items.append(item)
        except ValueError:
            continue

    return sorted(deadline_items, key=lambda x: x.get("_remaining_days", 999))


def check_sprint_status(root: str) -> dict:
    """현재 스프린트 상태 요약"""
    sprint_dir = os.path.join(root, "sprints", "current")
    if not os.path.exists(sprint_dir):
        return {}

    for filename in os.listdir(sprint_dir):
        if filename.endswith(".md"):
            fm = parse_frontmatter(os.path.join(sprint_dir, filename))
            return fm
    return {}


# ─── 메시지 포맷팅 ───────────────────────────────────────────

STATUS_EMOJI = {
    "backlog": "⚪", "todo": "🔴", "in-progress": "🟡",
    "blocked": "🚫", "review": "🔵", "done": "🟢", "cancelled": "⚫",
}

PRIORITY_EMOJI = {
    "critical": "🔥", "high": "🔺", "medium": "🔸", "low": "🔹",
}


def format_changed_message(changed_files: list[str], root: str) -> str:
    """변경된 파일에 대한 알림 메시지 생성"""
    lines = ["📢 **프로젝트 문서 업데이트**\n"]

    categorized = {"backlog": [], "sprints": [], "wiki": [], "기타": []}

    for filepath in changed_files:
        fm = parse_frontmatter(os.path.join(root, filepath))
        if not fm:
            continue

        item_id = fm.get("id", "")
        title = fm.get("title", filepath)
        status = fm.get("status", "")
        priority = fm.get("priority", "")
        assignee = fm.get("assignee", "")

        s_emoji = STATUS_EMOJI.get(status, "")
        p_emoji = PRIORITY_EMOJI.get(priority, "")

        display = f"  • {s_emoji} **{item_id}** {title}"
        if assignee:
            display += f" → {assignee}"
        if p_emoji:
            display += f" {p_emoji}"

        if filepath.startswith("backlog/"):
            item_type = fm.get("type", "")
            categorized["backlog"].append((item_type, display))
        elif filepath.startswith("sprints/"):
            categorized["sprints"].append(("sprint", display))
        elif filepath.startswith("wiki/"):
            categorized["wiki"].append(("wiki", display))
        else:
            categorized["기타"].append(("etc", display))

    if categorized["backlog"]:
        lines.append("**📋 백로그 변경**")
        for _, display in categorized["backlog"]:
            lines.append(display)
        lines.append("")

    if categorized["sprints"]:
        lines.append("**🏃 스프린트 변경**")
        for _, display in categorized["sprints"]:
            lines.append(display)
        lines.append("")

    if categorized["wiki"]:
        lines.append("**📖 위키 변경**")
        for _, display in categorized["wiki"]:
            lines.append(display)
        lines.append("")

    if categorized["기타"]:
        lines.append("**📄 기타 변경**")
        for _, display in categorized["기타"]:
            lines.append(display)
        lines.append("")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines.append(f"_업데이트: {timestamp}_")

    return "\n".join(lines)


def format_deadline_message(deadline_items: list[dict]) -> str:
    """마감일 임박 알림 메시지 생성"""
    lines = ["⏰ **마감일 임박 알림**\n"]

    overdue = [i for i in deadline_items if i["_remaining_days"] < 0]
    today_items = [i for i in deadline_items if i["_remaining_days"] == 0]
    upcoming = [i for i in deadline_items if i["_remaining_days"] > 0]

    if overdue:
        lines.append("🚨 **기한 초과**")
        for item in overdue:
            days = abs(item["_remaining_days"])
            lines.append(
                f"  • **{item.get('id')}** {item.get('title')} "
                f"— {days}일 초과! → {item.get('assignee', '미배정')}"
            )
        lines.append("")

    if today_items:
        lines.append("⚠️ **오늘 마감**")
        for item in today_items:
            lines.append(
                f"  • **{item.get('id')}** {item.get('title')} "
                f"→ {item.get('assignee', '미배정')}"
            )
        lines.append("")

    if upcoming:
        lines.append("📅 **곧 마감**")
        for item in upcoming:
            days = item["_remaining_days"]
            lines.append(
                f"  • **{item.get('id')}** {item.get('title')} "
                f"— {days}일 남음 → {item.get('assignee', '미배정')}"
            )
        lines.append("")

    if not (overdue or today_items or upcoming):
        return ""

    return "\n".join(lines)


def format_digest_message(items: list[dict], sprint_info: dict) -> str:
    """일일 다이제스트 메시지 생성"""
    lines = [f"📊 **데일리 다이제스트** — {datetime.now().strftime('%Y-%m-%d')}\n"]

    if sprint_info.get("title"):
        lines.append(f"**현재 스프린트**: {sprint_info.get('title', '')}")
        lines.append(f"**목표**: {sprint_info.get('goal', '')}")
        tp = sprint_info.get("total-points", "0")
        cp = sprint_info.get("completed-points", "0")
        lines.append(f"**진행률**: {cp} / {tp} 포인트\n")

    status_groups = {}
    for item in items:
        status = item.get("status", "backlog")
        if status in ("done", "cancelled"):
            continue
        status_groups.setdefault(status, []).append(item)

    status_order = ["blocked", "in-progress", "review", "todo", "backlog"]
    status_labels = {
        "blocked": "🚫 차단됨", "in-progress": "🟡 진행중",
        "review": "🔵 리뷰중", "todo": "🔴 할 일", "backlog": "⚪ 백로그",
    }

    for status in status_order:
        group = status_groups.get(status, [])
        if not group:
            continue
        lines.append(f"**{status_labels.get(status, status)}** ({len(group)}건)")
        for item in group:
            p = PRIORITY_EMOJI.get(item.get("priority", ""), "")
            lines.append(
                f"  • {p} **{item.get('id')}** {item.get('title')} "
                f"→ {item.get('assignee', '미배정')}"
            )
        lines.append("")

    return "\n".join(lines)


# ─── 웹훅 전송 ───────────────────────────────────────────────

def send_mattermost(webhook_url: str, message: str):
    """Mattermost 웹훅으로 메시지 전송 (폐쇄망 환경 주력)"""
    payload = {"text": message, "username": "프로젝트-봇", "icon_emoji": ":clipboard:"}
    _send_webhook(webhook_url, payload)


def send_slack(webhook_url: str, message: str):
    """Slack 웹훅으로 메시지 전송"""
    payload = {"text": message, "mrkdwn": True}
    _send_webhook(webhook_url, payload)


def send_discord(webhook_url: str, message: str):
    """Discord 웹훅으로 메시지 전송"""
    payload = {"content": message}
    _send_webhook(webhook_url, payload)


def send_teams(webhook_url: str, message: str):
    """Microsoft Teams 웹훅으로 메시지 전송"""
    payload = {"text": message}
    _send_webhook(webhook_url, payload)


def send_custom(webhook_url: str, message: str):
    """커스텀 웹훅 (범용 JSON POST)"""
    payload = {"message": message, "timestamp": datetime.now().isoformat()}
    _send_webhook(webhook_url, payload)


def send_gitlab_comment(project_id: str, message: str):
    """GitLab 이슈/MR 코멘트로 알림 (웹훅 없이 GitLab API 사용)"""
    gitlab_url = os.environ.get("CI_API_V4_URL", "")
    token = os.environ.get("CI_JOB_TOKEN", "") or os.environ.get("GITLAB_TOKEN", "")

    if not gitlab_url or not token:
        print("⚠️ GitLab API 환경변수가 설정되지 않았습니다. (CI_API_V4_URL, CI_JOB_TOKEN)")
        return

    snippet_url = f"{gitlab_url}/projects/{project_id}/snippets"
    payload = {
        "title": f"📊 알림 — {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "content": message,
        "visibility": "internal",
        "file_name": "notification.md",
    }
    data = json.dumps(payload).encode("utf-8")
    req = Request(snippet_url, data=data, headers={
        "Content-Type": "application/json",
        "PRIVATE-TOKEN": token,
    })
    try:
        with urlopen(req) as resp:
            print(f"✅ GitLab 스니펫 생성 성공 (HTTP {resp.status})")
    except URLError as e:
        print(f"❌ GitLab API 호출 실패: {e}")


def _send_webhook(url: str, payload: dict):
    """웹훅 HTTP POST 전송 (표준 라이브러리만 사용)"""
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = Request(url, data=data, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urlopen(req, timeout=10) as resp:
            print(f"✅ 알림 전송 성공 (HTTP {resp.status})")
    except URLError as e:
        print(f"❌ 알림 전송 실패: {e}")
        sys.exit(1)


def detect_platform(webhook_url: str) -> str:
    """웹훅 URL로 플랫폼 자동 감지"""
    if "mattermost" in webhook_url.lower():
        return "mattermost"
    elif "slack.com" in webhook_url:
        return "slack"
    elif "discord.com" in webhook_url or "discordapp.com" in webhook_url:
        return "discord"
    elif "webhook.office.com" in webhook_url or "microsoft" in webhook_url:
        return "teams"
    return "mattermost"


def send_notification(webhook_url: str, message: str, platform: str = ""):
    """플랫폼에 맞게 알림 전송"""
    if not message.strip():
        print("ℹ️ 알릴 내용이 없습니다.")
        return

    if not platform:
        platform = detect_platform(webhook_url)

    print(f"📤 {platform}으로 알림 전송 중...")

    senders = {
        "mattermost": send_mattermost,
        "slack": send_slack,
        "discord": send_discord,
        "teams": send_teams,
        "custom": send_custom,
    }
    sender = senders.get(platform, send_mattermost)
    sender(webhook_url, message)


# ─── CLI ─────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="프로젝트 문서 알림 시스템")
    parser.add_argument(
        "--mode", required=True,
        choices=["changed", "deadline", "digest"],
        help="알림 모드: changed(변경알림), deadline(마감임박), digest(일일요약)"
    )
    parser.add_argument("--webhook-url", required=True, help="Slack/Discord/Teams 웹훅 URL")
    parser.add_argument("--platform", default="", choices=["mattermost", "slack", "discord", "teams", "custom", "gitlab", ""], help="플랫폼 (자동감지)")
    parser.add_argument("--days", type=int, default=3, help="마감일 알림 기준 일수 (기본: 3일)")
    parser.add_argument("--dry-run", action="store_true", help="메시지만 출력하고 전송하지 않음")

    args = parser.parse_args()
    root = get_project_root()

    if args.mode == "changed":
        changed = get_changed_files()
        if not changed:
            print("ℹ️ 변경된 문서가 없습니다.")
            return
        message = format_changed_message(changed, root)

    elif args.mode == "deadline":
        items = scan_all_items(root)
        deadline_items = check_deadlines(items, args.days)
        message = format_deadline_message(deadline_items)

    elif args.mode == "digest":
        items = scan_all_items(root)
        sprint_info = check_sprint_status(root)
        message = format_digest_message(items, sprint_info)

    if args.dry_run:
        print("\n--- DRY RUN ---")
        print(message)
        print("--- END ---\n")
    elif args.platform == "gitlab":
        project_id = os.environ.get("CI_PROJECT_ID", "")
        send_gitlab_comment(project_id, message)
    else:
        send_notification(args.webhook_url, message, args.platform)


if __name__ == "__main__":
    main()
