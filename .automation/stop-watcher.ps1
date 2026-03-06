# Watcher 프로세스 종료

$automationDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$pidFile = Join-Path $automationDir ".watcher.pid"

if (-not (Test-Path $pidFile)) {
    Write-Host "ℹ️ 실행 중인 Watcher가 없습니다."
    exit 0
}

$pid = Get-Content $pidFile -ErrorAction SilentlyContinue
Remove-Item $pidFile -Force -ErrorAction SilentlyContinue

if ($pid -and (Get-Process -Id $pid -ErrorAction SilentlyContinue)) {
    Stop-Process -Id $pid -Force
    Write-Host "✅ Watcher를 종료했습니다. (PID: $pid)"
} else {
    Write-Host "ℹ️ Watcher 프로세스가 이미 종료된 상태입니다."
}
