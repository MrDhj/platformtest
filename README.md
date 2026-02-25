# GaussDB 问题管理平台

基于 Python（FastAPI + Jinja2）+ GaussDB 的问题管理平台，支持问题录入/导入/API 同步、产品改进项跟踪、运维能力分析。

## 环境要求

- Python 3.10+
- GaussDB 或 PostgreSQL（GaussDB 兼容 PostgreSQL 协议）

## 安装与运行

1. 创建虚拟环境并安装依赖：

   ```bash
   cd d:\cursorTest
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. 配置数据库：复制 `.env.example` 为 `.env`，修改 `DATABASE_URL` 为你的 GaussDB 连接串。

3. 启动应用：

   ```bash
   python run.py
   ```

   浏览器访问 http://127.0.0.1:8000

## 功能入口

- **首页** `/`：导航与说明
- **问题列表** `/problems/`：问题 CRUD、新建、编辑
- **产品改进项** `/improvements/`：改进项列表、新建、编辑
- **改进看板** `/improvements/board`：按状态看板视图
- **导入问题** `/import_export/`：下载 Excel 模板、上传导入
- **人员与团队** `/teams/`：查看团队与人员（新建可调 API）
- **运维能力分析** `/analytics/`：按人/团队/根因/分类统计

## API 同步

外部系统可调用 `POST /sync/problem` 推送问题（JSON body 见接口文档）。后续可扩展鉴权与幂等（如 `external_id`）。

## 数据库

首次启动时会自动创建表（`init_db`）。若需单独建表：`python -m app.init_db`。

## 测试数据（网页可视化）

1. 启动应用后，在浏览器打开 **导入问题** 或顶部导航 **填充测试数据**，或直接访问：`http://127.0.0.1:8000/import_export/seed`
2. 点击 **执行填充**，系统会清空现有问题/改进项/人员/团队后写入完整测试数据。
3. 在结果页点击 **问题列表**、**改进看板**、**运维能力分析** 验证列表与图表是否有数据。

填充内容：约 230 条问题、5 个团队、约 20 名人员、46 条产品改进项（覆盖待分析/已纳入/开发中/已发布/已闭环，看板每列均有数据），部分问题无处理人/无团队，部分问题已关联改进项。

命令行方式（项目根目录）：`py -m app.seed_data`
