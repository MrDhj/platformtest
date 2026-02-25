# 在项目根目录执行：初始化 Git、添加文件、首次提交
# 使用：在 PowerShell 中 cd D:\cursorTest，然后 .\scripts\git_init_and_commit.ps1

$ErrorActionPreference = "Stop"
$projectRoot = (Get-Item $PSScriptRoot).Parent.FullName
Set-Location $projectRoot

# 检查 git 是否可用
$git = $null
if (Get-Command git -ErrorAction SilentlyContinue) { $git = "git" }
elseif (Test-Path "C:\Program Files\Git\bin\git.exe") { $git = "C:\Program Files\Git\bin\git.exe" }
elseif (Test-Path "C:\Program Files (x86)\Git\bin\git.exe") { $git = "C:\Program Files (x86)\Git\bin\git.exe" }

if (-not $git) {
    Write-Host "未检测到 Git。请先安装：https://git-scm.com/download/win" -ForegroundColor Yellow
    exit 1
}

Write-Host "使用: $git" -ForegroundColor Cyan
& $git --version

if (Test-Path "$projectRoot\.git") {
    Write-Host "仓库已存在，跳过 init。" -ForegroundColor Gray
} else {
    & $git init
    Write-Host "已执行 git init" -ForegroundColor Green
}

& $git add .
Write-Host "已执行 git add ." -ForegroundColor Green

$status = & $git status --short
if ([string]::IsNullOrWhiteSpace($status)) {
    Write-Host "没有需要提交的变更（可能已经提交过）。" -ForegroundColor Gray
    exit 0
}

& $git commit -m "Initial commit: GaussDB 问题管理平台"
Write-Host "已执行 git commit" -ForegroundColor Green
Write-Host ""
Write-Host "Next: Create repo on GitHub, then run:" -ForegroundColor Yellow
Write-Host "  git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git" -ForegroundColor White
Write-Host "  git branch -M main" -ForegroundColor White
Write-Host "  git push -u origin main" -ForegroundColor White
