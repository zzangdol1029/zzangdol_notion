@echo off
title 프로젝트 문서 감시 서비스
cd /d "%~dp0.."
python .automation\watcher.py
pause
