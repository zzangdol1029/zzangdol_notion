@echo off
chcp 65001 >nul
title 프로젝트 문서 감시 - 백그라운드 시작

cd /d "%~dp0.."

echo.
echo [프로젝트 문서 감시 서비스]
echo 설정: .automation\watcher-config.json
echo.

powershell -ExecutionPolicy Bypass -File "%~dp0start-watcher-background.ps1"

echo.
pause
