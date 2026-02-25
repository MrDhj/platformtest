@echo off
chcp 65001 >nul
cd /d "%~dp0\.."

where git >nul 2>&1
if errorlevel 1 (
    echo 未检测到 Git。请先安装：https://git-scm.com/download/win
    exit /b 1
)

if not exist ".git" (
    git init
    echo 已执行 git init
) else (
    echo 仓库已存在，跳过 init。
)

git add .
echo 已执行 git add .

git status --short | findstr /r "." >nul 2>&1
if errorlevel 1 (
    echo 没有需要提交的变更（可能已经提交过）。
    exit /b 0
)

git commit -m "Initial commit: GaussDB 问题管理平台"
echo 已执行 git commit
echo.
echo 下一步：在 GitHub 新建仓库后，执行：
echo   git remote add origin https://github.com/你的用户名/仓库名.git
echo   git branch -M main
echo   git push -u origin main
pause
