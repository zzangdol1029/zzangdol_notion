# 프로젝트 문서 감시 서비스 - 백그라운드 실행
# watcher-config.json 설정을 사용하여 백그라운드에서 실행합니다.

$ErrorActionPreference = "Stop"
$automationDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = Split-Path -Parent $automationDir
$watcherScript = Join-Path $automationDir "watcher.py"
$logFile = Join-Path $automationDir "watcher.log"
$pidFile = Join-Path $automationDir ".watcher.pid"

# 이미 실행 중인지 확인
if (Test-Path $pidFile) {
    $oldPid = Get-Content $pidFile -ErrorAction SilentlyContinue
    if ($oldPid -and (Get-Process -Id $oldPid -ErrorAction SilentlyContinue)) {
        Write-Host "⚠️ Watcher가 이미 실행 중입니다. (PID: $oldPid)"
        Write-Host "   종료하려면: .\.automation\stop-watcher.ps1"
        exit 1
    }
}

# 백그라운드로 실행 (창 숨김, 로그 파일로 출력)
$env:PYTHONUNBUFFERED = "1"  # 로그 실시간 기록
$process = Start-Process -FilePath "python" `
    -ArgumentList "`"$watcherScript`"" `
    -WorkingDirectory $projectRoot `
    -WindowStyle Hidden `
    -PassThru `
    -RedirectStandardOutput $logFile `
    -RedirectStandardError "$logFile.err"

$process.Id | Out-File -FilePath $pidFile -Encoding utf8
Write-Host "✅ Watcher가 백그라운드에서 시작되었습니다."
Write-Host "   프로젝트: $projectRoot"
Write-Host "   설정: .automation\watcher-config.json"
Write-Host "   로그: .automation\watcher.log"
Write-Host "   PID: $($process.Id)"
Write-Host ""
Write-Host "종료: .\.automation\stop-watcher.ps1"
