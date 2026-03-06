#!/bin/bash
# ═══════════════════════════════════════════════════════
# 프로젝트 문서 알림 서비스 — 서버 설치 스크립트
# ═══════════════════════════════════════════════════════
#
# 사용법:
#   chmod +x install.sh
#   sudo ./install.sh
#
# 수행 작업:
#   1. 서비스 계정 생성 (project-docs)
#   2. GitLab 저장소 클론
#   3. systemd 서비스 등록 (자동 시작)
#   4. 타이머 등록 (마감일/다이제스트 스케줄)
#
# ═══════════════════════════════════════════════════════

set -e

# ─── 설정 (이 부분을 환경에 맞게 수정하세요) ────────────

GITLAB_URL="http://gitlab.내부도메인/그룹/project-docs.git"
MATTERMOST_WEBHOOK="http://mattermost.내부도메인:8065/hooks/웹훅ID"
INSTALL_DIR="/opt/project-docs"
SERVICE_USER="project-docs"
PYTHON_BIN="/usr/bin/python3"

# ─── 색상 ────────────────────────────────────────────

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

info()  { echo -e "${GREEN}[INFO]${NC} $1"; }
warn()  { echo -e "${YELLOW}[WARN]${NC} $1"; }
error() { echo -e "${RED}[ERROR]${NC} $1"; exit 1; }

# ─── 사전 검사 ───────────────────────────────────────

if [ "$EUID" -ne 0 ]; then
    error "root 권한이 필요합니다. sudo ./install.sh 로 실행하세요."
fi

command -v git >/dev/null 2>&1 || error "git이 설치되어 있지 않습니다."
command -v $PYTHON_BIN >/dev/null 2>&1 || error "python3이 설치되어 있지 않습니다."

echo ""
echo "═══════════════════════════════════════════════════"
echo " 프로젝트 문서 알림 서비스 설치"
echo "═══════════════════════════════════════════════════"
echo ""
echo " GitLab:     $GITLAB_URL"
echo " Mattermost: $MATTERMOST_WEBHOOK"
echo " 설치 경로:  $INSTALL_DIR"
echo " 서비스 계정: $SERVICE_USER"
echo ""
read -p "계속하시겠습니까? (y/N) " -n 1 -r
echo ""
[[ $REPLY =~ ^[Yy]$ ]] || exit 0

# ─── 1. 서비스 계정 생성 ─────────────────────────────

if id "$SERVICE_USER" &>/dev/null; then
    info "서비스 계정 '$SERVICE_USER' 이미 존재"
else
    info "서비스 계정 생성: $SERVICE_USER"
    useradd --system --shell /bin/bash --home-dir $INSTALL_DIR $SERVICE_USER
fi

# ─── 2. 저장소 클론 ──────────────────────────────────

if [ -d "$INSTALL_DIR/.git" ]; then
    info "저장소가 이미 존재합니다. pull 실행..."
    cd $INSTALL_DIR
    sudo -u $SERVICE_USER git pull origin main
else
    info "GitLab 저장소 클론..."
    git clone $GITLAB_URL $INSTALL_DIR
    chown -R $SERVICE_USER:$SERVICE_USER $INSTALL_DIR
fi

# ─── 3. 설정 파일 생성 ───────────────────────────────

CONFIG_FILE="$INSTALL_DIR/.automation/watcher-config.json"

if [ ! -f "$CONFIG_FILE" ] || grep -q "여기에" "$CONFIG_FILE"; then
    info "설정 파일 생성..."
    cat > $CONFIG_FILE << CONFIGEOF
{
  "interval_seconds": 300,
  "git_remote": "origin",
  "git_branch": "main",

  "notifications": {
    "mattermost": {
      "enabled": true,
      "webhook_url": "$MATTERMOST_WEBHOOK"
    }
  },

  "schedule": {
    "deadline_alert_time": "09:00",
    "digest_time": "09:05",
    "weekly_reminder_day": "friday",
    "weekly_reminder_time": "16:00"
  }
}
CONFIGEOF
    chown $SERVICE_USER:$SERVICE_USER $CONFIG_FILE
fi

# ─── 4. systemd 서비스 등록 ──────────────────────────

info "systemd 서비스 등록..."

cat > /etc/systemd/system/project-docs-watcher.service << EOF
[Unit]
Description=프로젝트 문서 감시 서비스
After=network.target

[Service]
Type=simple
User=$SERVICE_USER
WorkingDirectory=$INSTALL_DIR
ExecStart=$PYTHON_BIN $INSTALL_DIR/.automation/watcher.py
Restart=always
RestartSec=30
StandardOutput=journal
StandardError=journal

Environment=PYTHONUNBUFFERED=1
Environment=LANG=ko_KR.UTF-8

[Install]
WantedBy=multi-user.target
EOF

# ─── 5. systemd 타이머 등록 (슬래시 커맨드 서버) ─────

cat > /etc/systemd/system/project-docs-slash.service << EOF
[Unit]
Description=프로젝트 문서 슬래시 커맨드 서버
After=network.target

[Service]
Type=simple
User=$SERVICE_USER
WorkingDirectory=$INSTALL_DIR
ExecStart=$PYTHON_BIN $INSTALL_DIR/.automation/slash-server.py --port 5000
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

Environment=PYTHONUNBUFFERED=1
Environment=LANG=ko_KR.UTF-8

[Install]
WantedBy=multi-user.target
EOF

# ─── 6. 서비스 활성화 및 시작 ────────────────────────

info "서비스 활성화..."
systemctl daemon-reload
systemctl enable project-docs-watcher.service
systemctl enable project-docs-slash.service
systemctl start project-docs-watcher.service
systemctl start project-docs-slash.service

# ─── 7. 상태 확인 ────────────────────────────────────

echo ""
echo "═══════════════════════════════════════════════════"
info "설치 완료!"
echo "═══════════════════════════════════════════════════"
echo ""
echo " 서비스 상태 확인:"
echo "   systemctl status project-docs-watcher"
echo "   systemctl status project-docs-slash"
echo ""
echo " 로그 확인:"
echo "   journalctl -u project-docs-watcher -f"
echo "   journalctl -u project-docs-slash -f"
echo ""
echo " 서비스 제어:"
echo "   systemctl restart project-docs-watcher"
echo "   systemctl stop project-docs-watcher"
echo ""
echo " 슬래시 커맨드 서버:"
echo "   http://$(hostname -I | awk '{print $1}'):5000/slash"
echo ""
echo "═══════════════════════════════════════════════════"

systemctl status project-docs-watcher --no-pager
echo ""
systemctl status project-docs-slash --no-pager
