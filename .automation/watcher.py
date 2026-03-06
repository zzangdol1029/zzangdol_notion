"""
프로젝트 문서 감시 서비스 (로컬 PC용)
======================================
PC에서 백그라운드로 실행하며, GitLab 저장소의 변경을 감지하여
Slack/카카오워크/이메일 등으로 팀원에게 알림을 보냅니다.

사용법:
    python watcher.py                          # 기본 설정으로 실행
    python watcher.py --interval 300           # 5분마다 체크
    python watcher.py --once                   # 1회만 체크 후 종료
    python watcher.py --install-service        # Windows 시작프로그램 등록

설정:
    같은 폴더의 watcher-config.json 파일에서 설정합니다.

외부 의존성 없음 — Python 표준 라이브러리만 사용합니다.
"""

import os
import sys
import json
import time
import hashlib
import smtplib
import subprocess
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from urllib.request import Request, urlopen
from urllib.error import URLError

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
CONFIG_PATH = SCRIPT_DIR / "watcher-config.json"
STATE_PATH = SCRIPT_DIR / ".watcher-state.json"

DEFAULT_CONFIG = {
    "interval_seconds": 300,
    "git_remote": "origin",
    "git_branch": "main",

    "notifications": {
        "slack": {
            "enabled": False,
            "webhook_url": "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"
        },
        "mattermost": {
            "enabled": False,
            "webhook_url": "http://mattermost.내부도메인/hooks/YOUR_HOOK_ID"
        },
        "kakaowork": {
            "enabled": False,
            "webhook_url": "https://api.kakaowork.com/v1/messages/YOUR_BOT_URL"
        },
        "discord": {
            "enabled": False,
            "webhook_url": "https://discord.com/api/webhooks/YOUR/WEBHOOK"
        },
        "teams": {
            "enabled": False,
            "webhook_url": "https://outlook.office.com/webhook/YOUR/URL"
        },
        "email": {
            "enabled": False,
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "use_tls": True,
            "username": "your-email@gmail.com",
            "password": "your-app-password",
            "from_addr": "your-email@gmail.com",
            "to_addrs": ["teammate1@gmail.com", "teammate2@gmail.com"],
            "subject_prefix": "[프로젝트문서]"
        }
    },

    "schedule": {
        "deadline_alert_time": "09:00",
        "digest_time": "09:05",
        "weekly_reminder_day": "friday",
        "weekly_reminder_time": "16:00"
    }
}


def load_config() -> dict:
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(DEFAULT_CONFIG, f, ensure_ascii=False, indent=2)
    print(f"📝 설정 파일이 생성되었습니다: {CONFIG_PATH}")
    print("   웹훅 URL이나 이메일 정보를 설정한 후 다시 실행하세요.")
    return DEFAULT_CONFIG


def load_state() -> dict:
    if STATE_PATH.exists():
        with open(STATE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"last_commit": "", "last_deadline_alert": "", "last_digest": "", "last_weekly": ""}


def save_state(state: dict):
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


# ─── Git 연동 ────────────────────────────────────────────────

def git_pull(remote: str, branch: str) -> bool:
    """원격 저장소에서 최신 변경사항을 가져옴"""
    try:
        result = subprocess.run(
            ["git", "pull", remote, branch],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT)
        )
        if "Already up to date" in result.stdout:
            return False
        if result.returncode == 0:
            return True
        print(f"⚠️ git pull 실패: {result.stderr.strip()}")
        return False
    except FileNotFoundError:
        print("❌ git이 설치되어 있지 않습니다.")
        return False


def git_fetch_check(remote: str, branch: str) -> bool:
    """fetch만 하고 새 커밋이 있는지 확인 (pull 전 체크)"""
    try:
        subprocess.run(
            ["git", "fetch", remote], capture_output=True, cwd=str(PROJECT_ROOT)
        )
        result = subprocess.run(
            ["git", "log", f"HEAD..{remote}/{branch}", "--oneline"],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT)
        )
        return bool(result.stdout.strip())
    except Exception:
        return False


def get_latest_commit() -> str:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT)
        )
        return result.stdout.strip()
    except Exception:
        return ""


def get_changed_files_between(old_commit: str, new_commit: str) -> list[str]:
    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", old_commit, new_commit],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT)
        )
        return [f for f in result.stdout.strip().split("\n") if f.endswith(".md") and f]
    except Exception:
        return []


def get_commit_info(commit: str) -> dict:
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%an|%s|%ai", commit],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT)
        )
        parts = result.stdout.strip().split("|", 2)
        return {"author": parts[0], "message": parts[1], "date": parts[2]} if len(parts) >= 3 else {}
    except Exception:
        return {}


# ─── Frontmatter 파싱 (notify.py 재사용) ─────────────────────

sys.path.insert(0, str(SCRIPT_DIR))
from notify import (
    parse_frontmatter, scan_all_items, check_deadlines, check_sprint_status,
    format_changed_message, format_deadline_message, format_digest_message,
)


# ─── 알림 전송 ───────────────────────────────────────────────

def send_webhook(url: str, payload: dict):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = Request(url, data=data, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urlopen(req, timeout=10) as resp:
            return resp.status
    except URLError as e:
        print(f"  ❌ 웹훅 실패: {e}")
        return None


def send_email(config: dict, subject: str, body: str):
    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"{config['subject_prefix']} {subject}"
    msg["From"] = config["from_addr"]
    msg["To"] = ", ".join(config["to_addrs"])
    msg.attach(MIMEText(body, "plain", "utf-8"))

    try:
        if config.get("use_tls"):
            server = smtplib.SMTP(config["smtp_server"], config["smtp_port"])
            server.starttls()
        else:
            server = smtplib.SMTP(config["smtp_server"], config["smtp_port"])

        server.login(config["username"], config["password"])
        server.sendmail(config["from_addr"], config["to_addrs"], msg.as_string())
        server.quit()
        print("  ✅ 이메일 전송 성공")
    except Exception as e:
        print(f"  ❌ 이메일 전송 실패: {e}")


def broadcast(config: dict, message: str, subject: str = "알림"):
    """활성화된 모든 채널로 알림 전송"""
    notif = config.get("notifications", {})
    sent = False

    for platform in ["slack", "mattermost", "kakaowork", "discord", "teams"]:
        cfg = notif.get(platform, {})
        if not cfg.get("enabled"):
            continue

        url = cfg.get("webhook_url", "")
        if not url or "YOUR" in url:
            continue

        print(f"  📤 {platform}으로 전송 중...")

        if platform == "discord":
            payload = {"content": message}
        elif platform == "kakaowork":
            payload = {"text": message}
        else:
            payload = {"text": message}

        status = send_webhook(url, payload)
        if status:
            print(f"  ✅ {platform} 전송 성공")
            sent = True

    email_cfg = notif.get("email", {})
    if email_cfg.get("enabled") and email_cfg.get("username") and "your-email" not in email_cfg.get("username", ""):
        print("  📧 이메일 전송 중...")
        send_email(email_cfg, subject, message)
        sent = True

    if not sent:
        print("  ⚠️ 활성화된 알림 채널이 없습니다. watcher-config.json을 확인하세요.")


# ─── 스케줄 체크 ──────────────────────────────────────────────

def should_run_scheduled(state: dict, schedule: dict, task_name: str, target_time: str, target_day: str = "") -> bool:
    """스케줄된 작업을 실행할 시간인지 확인"""
    now = datetime.now()
    today = now.strftime("%Y-%m-%d")
    current_time = now.strftime("%H:%M")
    last_run = state.get(f"last_{task_name}", "")

    if target_day:
        day_names = {"monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3,
                     "friday": 4, "saturday": 5, "sunday": 6}
        if now.weekday() != day_names.get(target_day.lower(), -1):
            return False

    if last_run == today:
        return False

    if current_time >= target_time:
        return True

    return False


# ─── 메인 루프 ───────────────────────────────────────────────

def check_once(config: dict, state: dict) -> dict:
    """1회 체크 실행"""
    remote = config.get("git_remote", "origin")
    branch = config.get("git_branch", "main")
    schedule = config.get("schedule", {})
    now = datetime.now()
    today = now.strftime("%Y-%m-%d")

    # 1. Git 변경 감지
    print(f"\n🔍 [{now.strftime('%H:%M:%S')}] 변경사항 확인 중...")

    old_commit = get_latest_commit()
    has_new = git_pull(remote, branch)

    if has_new:
        new_commit = get_latest_commit()
        commit_info = get_commit_info(new_commit)
        changed = get_changed_files_between(old_commit, new_commit)

        if changed:
            print(f"📢 {len(changed)}개 문서 변경 감지! (by {commit_info.get('author', '?')})")
            message = format_changed_message(changed, str(PROJECT_ROOT))
            author = commit_info.get("author", "")
            if author:
                message += f"\n_커밋: {author} — {commit_info.get('message', '')}_"
            broadcast(config, message, "문서 변경 알림")

        state["last_commit"] = new_commit
    else:
        print("  변경 없음")

    # 2. 마감일 알림 (매일 지정 시간)
    deadline_time = schedule.get("deadline_alert_time", "09:00")
    if should_run_scheduled(state, schedule, "deadline_alert", deadline_time):
        print("\n⏰ 마감일 알림 실행...")
        items = scan_all_items(str(PROJECT_ROOT))
        deadline_items = check_deadlines(items, 3)
        message = format_deadline_message(deadline_items)
        if message:
            broadcast(config, message, "마감일 임박 알림")
        state["last_deadline_alert"] = today

    # 3. 데일리 다이제스트 (매일 지정 시간)
    digest_time = schedule.get("digest_time", "09:05")
    if should_run_scheduled(state, schedule, "digest", digest_time):
        print("\n📊 데일리 다이제스트 실행...")
        items = scan_all_items(str(PROJECT_ROOT))
        sprint_info = check_sprint_status(str(PROJECT_ROOT))
        message = format_digest_message(items, sprint_info)
        if message:
            broadcast(config, message, "데일리 다이제스트")
        state["last_digest"] = today

    # 4. 주간 보고 리마인더 (금요일 지정 시간)
    weekly_day = schedule.get("weekly_reminder_day", "friday")
    weekly_time = schedule.get("weekly_reminder_time", "16:00")
    if should_run_scheduled(state, schedule, "weekly", weekly_time, weekly_day):
        print("\n📝 주간 보고 리마인더...")
        week = now.strftime("%Y-W%V")
        message = (
            f"📝 **주간 보고 리마인더**\n\n"
            f"이번 주 주간 보고를 작성해 주세요.\n\n"
            f"📄 파일: `reports/weekly/{week}.md`\n"
            f"📋 템플릿: `.templates/weekly-report.md`\n\n"
            f"마감: 오늘 18:00까지"
        )
        broadcast(config, message, "주간 보고 리마인더")
        state["last_weekly"] = today

    save_state(state)
    return state


def run_loop(config: dict):
    """지속적으로 실행되는 감시 루프"""
    interval = config.get("interval_seconds", 300)
    state = load_state()

    print("=" * 50)
    print("📋 프로젝트 문서 감시 서비스 시작")
    print(f"   저장소: {PROJECT_ROOT}")
    print(f"   체크 주기: {interval}초 ({interval // 60}분)")
    print(f"   설정 파일: {CONFIG_PATH}")
    print("=" * 50)

    notif = config.get("notifications", {})
    active = [k for k, v in notif.items() if v.get("enabled")]
    if active:
        print(f"   활성 채널: {', '.join(active)}")
    else:
        print("   ⚠️ 활성화된 알림 채널이 없습니다!")

    schedule = config.get("schedule", {})
    print(f"   마감일 알림: 매일 {schedule.get('deadline_alert_time', '09:00')}")
    print(f"   다이제스트:  매일 {schedule.get('digest_time', '09:05')}")
    print(f"   주간 리마인더: {schedule.get('weekly_reminder_day', 'friday')} {schedule.get('weekly_reminder_time', '16:00')}")
    print("=" * 50)
    print("Ctrl+C로 종료\n")

    try:
        while True:
            state = check_once(config, state)
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\n\n👋 감시 서비스를 종료합니다.")
        save_state(state)


def install_startup(config: dict):
    """Windows 시작프로그램에 등록"""
    import winreg

    python_path = sys.executable
    script_path = str(Path(__file__).resolve())
    command = f'"{python_path}" "{script_path}"'

    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Run",
            0, winreg.KEY_SET_VALUE
        )
        winreg.SetValueEx(key, "ProjectDocsWatcher", 0, winreg.REG_SZ, command)
        winreg.CloseKey(key)
        print("✅ Windows 시작프로그램에 등록되었습니다.")
        print(f"   명령어: {command}")
        print("   PC 부팅 시 자동으로 감시 서비스가 시작됩니다.")
        print("   제거하려면: --uninstall-service 옵션을 사용하세요.")
    except Exception as e:
        print(f"❌ 등록 실패: {e}")


def uninstall_startup():
    """Windows 시작프로그램에서 제거"""
    import winreg

    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Run",
            0, winreg.KEY_SET_VALUE
        )
        winreg.DeleteValue(key, "ProjectDocsWatcher")
        winreg.CloseKey(key)
        print("✅ Windows 시작프로그램에서 제거되었습니다.")
    except FileNotFoundError:
        print("ℹ️ 등록된 항목이 없습니다.")
    except Exception as e:
        print(f"❌ 제거 실패: {e}")


# ─── CLI ─────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="프로젝트 문서 감시 서비스")
    parser.add_argument("--interval", type=int, help="체크 주기 (초)")
    parser.add_argument("--once", action="store_true", help="1회만 체크 후 종료")
    parser.add_argument("--install-service", action="store_true", help="Windows 시작프로그램 등록")
    parser.add_argument("--uninstall-service", action="store_true", help="Windows 시작프로그램 제거")

    args = parser.parse_args()
    config = load_config()

    if args.install_service:
        install_startup(config)
        return

    if args.uninstall_service:
        uninstall_startup()
        return

    if args.interval:
        config["interval_seconds"] = args.interval

    if args.once:
        state = load_state()
        check_once(config, state)
    else:
        run_loop(config)


if __name__ == "__main__":
    main()
