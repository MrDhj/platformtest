# 将项目推送到 GitHub

## 1. 安装 Git（若未安装）

- Windows：从 [https://git-scm.com/download/win](https://git-scm.com/download/win) 下载并安装，安装时勾选「Add Git to PATH」。
- 安装后在终端执行 `git --version` 确认可用。

## 2. 在项目目录初始化并提交

在 PowerShell 或 CMD 中进入项目根目录后执行：

```bash
cd D:\cursorTest

# 初始化仓库
git init

# 添加所有文件（.gitignore 已排除 venv、.env 等）
git add .

# 查看将要提交的文件（确认没有 .env）
git status

# 首次提交
git commit -m "Initial commit: GaussDB 问题管理平台"
```

## 3. 在 GitHub 上创建仓库

1. 登录 [GitHub](https://github.com)。
2. 点击右上角 **+** → **New repository**。
3. 填写：
   - **Repository name**：例如 `gaussdb-problem-platform` 或 `cursorTest`。
   - **Description**（可选）：GaussDB 问题管理平台，Python + FastAPI。
   - 选择 **Public**。
   - **不要**勾选 "Add a README"（本地已有代码）。
4. 点击 **Create repository**。

## 4. 关联远程仓库并推送

创建完成后，GitHub 会给出仓库地址，例如 `https://github.com/你的用户名/gaussdb-problem-platform.git`。在项目目录执行（替换为你的仓库地址）：

```bash
# 添加远程仓库（替换为你的 GitHub 仓库 URL）
git remote add origin https://github.com/你的用户名/仓库名.git

# 主分支命名为 main（若 GitHub 默认是 main）
git branch -M main

# 推送
git push -u origin main
```

若使用 SSH 地址，例如：

```bash
git remote add origin git@github.com:你的用户名/仓库名.git
git branch -M main
git push -u origin main
```

## 5. 后续更新

修改代码后提交并推送：

```bash
git add .
git commit -m "描述本次修改"
git push
```

## 说明

- 项目根目录下的 **.gitignore** 已配置：不会提交 `venv/`、`.env`、`__pycache__/` 等，避免泄露数据库密码。
- 若希望把生成的 Word/PPT 也纳入仓库，可编辑 `.gitignore`，删除或注释掉 `docs/*.docx`、`docs/*.pptx` 相关行。
