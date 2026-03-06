#!/bin/bash
# 서비스 제거 스크립트

set -e

echo "프로젝트 문서 알림 서비스를 제거합니다."
read -p "계속하시겠습니까? (y/N) " -n 1 -r
echo ""
[[ $REPLY =~ ^[Yy]$ ]] || exit 0

systemctl stop project-docs-watcher.service 2>/dev/null || true
systemctl stop project-docs-slash.service 2>/dev/null || true
systemctl disable project-docs-watcher.service 2>/dev/null || true
systemctl disable project-docs-slash.service 2>/dev/null || true

rm -f /etc/systemd/system/project-docs-watcher.service
rm -f /etc/systemd/system/project-docs-slash.service
systemctl daemon-reload

echo "✅ 서비스가 제거되었습니다."
echo "   저장소 폴더(/opt/project-docs)는 수동으로 삭제하세요."
