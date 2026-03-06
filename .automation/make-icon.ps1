# 프로젝트 문서 허브 아이콘 생성 (.ico)
Add-Type -AssemblyName System.Drawing

$projectRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$iconPath = Join-Path $projectRoot "project-docs-icon.ico"

$size = 256
$bmp = New-Object System.Drawing.Bitmap($size, $size)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.Clear([System.Drawing.Color]::FromArgb(255, 30, 58, 95))

$pen = New-Object System.Drawing.Pen([System.Drawing.Color]::White, 4)
$m = [int]($size * 0.12)
$w = $size - $m * 2
$h = [int]($w * 1.15)
$x = $m
$y = [int](($size - $h) / 2)
$g.DrawRectangle($pen, $x, $y, $w, $h)

$cs = [int]($size * 0.18)
$cx = $x + [int]($w * 0.12)
$cy = $y + [int]($h * 0.12)
$g.DrawLine($pen, $cx, $cy + $cs/2, $cx + $cs/3, $cy + $cs)
$g.DrawLine($pen, $cx + $cs/3, $cy + $cs, $cx + $cs, $cy)
$g.Dispose()

$icon = [System.Drawing.Icon]::FromHandle($bmp.GetHicon())
$icon.Clone() | ForEach-Object { $_.Save($iconPath); $_.Dispose() }
$bmp.Dispose()

Write-Host "✅ 아이콘 생성됨: project-docs-icon.ico"
