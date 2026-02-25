# -*- coding: utf-8 -*-
"""
生成工作总结的 Word(.docx) 与 PowerPoint(.pptx)。
运行：在项目根目录执行  py scripts/build_summary_docs.py
输出：docs/工作总结_GaussDB问题管理平台.docx 与 docs/工作总结_GaussDB问题管理平台.pptx
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DOCS.mkdir(exist_ok=True)

# ---------- Word ----------
def build_docx():
    from docx import Document
    from docx.shared import Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    doc = Document()
    doc.styles["Normal"].font.size = Pt(11)
    doc.styles["Normal"].font.name = "微软雅黑"

    def add_heading(text, level=1):
        p = doc.add_heading(text, level=level)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        return p

    def add_para(text, bold=False):
        p = doc.add_paragraph()
        r = p.add_run(text)
        r.bold = bold
        r.font.name = "微软雅黑"
        r.font.size = Pt(11)
        return p

    add_heading("GaussDB 问题管理平台 — 工作小结", 0)
    add_para("日期：2025-02-22    角色：开发与问题修复")
    doc.add_paragraph()

    add_heading("1. 项目目标", level=1)
    doc.add_paragraph("构建面向 GaussDB 运维的问题管理平台，结合现网问题识别一线运维能力不足与产品能力改进方向。第一期覆盖：问题管理、多源接入、产品改进跟踪、运维能力分析。", style="List Bullet")
    doc.add_paragraph()

    add_heading("2. 技术栈与架构", level=1)
    for s in ["后端：Python + FastAPI + SQLAlchemy", "数据库：GaussDB（兼容 PostgreSQL 协议）", "前端：Jinja2 服务端渲染 + 纯 HTML/CSS", "图表：纯 HTML/CSS（柱状条 + conic-gradient 饼图），不依赖 Chart.js"]:
        doc.add_paragraph(s, style="List Bullet")
    doc.add_paragraph()

    add_heading("3. 已完成功能模块", level=1)
    rows = [
        ("问题管理", "问题 CRUD、列表筛选、详情、新建/编辑、根因/状态/处理人/团队"),
        ("产品改进项", "改进项 CRUD、与问题多对多关联、五状态流转"),
        ("改进看板", "五列看板 + 柱状图/饼图（纯 CSS）"),
        ("导入问题", "Excel 模板下载、批量上传导入"),
        ("填充测试数据", "网页一键写入约 120 条问题、26 条改进项、5 团队、约 20 人"),
        ("人员与团队", "团队/人员维护与展示"),
        ("运维能力分析", "按人/团队/根因/分类统计 + 柱状图/饼图"),
    ]
    t = doc.add_table(rows=1 + len(rows), cols=2)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "模块"
    t.rows[0].cells[1].text = "说明"
    for i, (a, b) in enumerate(rows):
        t.rows[i + 1].cells[0].text = a
        t.rows[i + 1].cells[1].text = b
    doc.add_paragraph()

    add_heading("4. 关键问题与修复", level=1)
    add_heading("4.1 数据库与连接", level=2)
    doc.add_paragraph("现象：连接 GaussDB 报错 Could not determine version from string '(openGauss 7.0.0-RC1 ...)'。原因：SQLAlchemy 的 PostgreSQL 方言只识别标准版本串。处理：替换 PGDialect._get_server_version_info，解析 GaussDB/OpenGauss 版本并返回兼容版本号。", style="List Bullet")
    add_heading("4.2 环境与配置", level=2)
    doc.add_paragraph("新增 .env、load_dotenv(encoding=\"utf-8\")；连接串与 docker-compose 一致（端口 15432）。", style="List Bullet")
    add_heading("4.3 列表/看板 500", level=2)
    doc.add_paragraph("原因：模板渲染时延迟加载、会话已关闭。处理：相关查询使用 joinedload 预加载关联。", style="List Bullet")
    add_heading("4.4 图表空白", level=2)
    doc.add_paragraph("原因：依赖 Chart.js CDN 未加载成功。处理：弃用 Chart.js，改为纯 HTML/CSS 柱状条与 conic-gradient 饼图。", style="List Bullet")
    add_heading("4.5 看板无数据引导", level=2)
    doc.add_paragraph("当改进项总数为 0 时展示橙色提示 +「一键填充测试数据」按钮。", style="List Bullet")
    doc.add_paragraph()

    add_heading("5. 测试数据与网页可视化", level=1)
    doc.add_paragraph("脚本 app/seed_data.py，run_seed(db) 供 Web 或命令行调用。内容：约 120 条问题、26 条改进项、5 团队、约 20 人。网页入口 /import_export/seed，执行填充后结果页带链接。", style="List Bullet")
    doc.add_paragraph()

    add_heading("6. 首页与看板展示优化", level=1)
    doc.add_paragraph("首页：渐变 hero、五项统计、六宫格功能卡片。看板：柱状图+饼图+五列看板；无数据时提示与一键填充。", style="List Bullet")
    doc.add_paragraph()

    add_heading("7. 交付物与使用方式", level=1)
    doc.add_paragraph("代码：项目目录；文档：README、Docker/GaussDB 安装说明。运行：配置 .env → py run.py → http://127.0.0.1:8000。测试数据：浏览器打开「填充测试数据」执行后验证。", style="List Bullet")
    doc.add_paragraph()

    add_heading("8. 建议后续可做", level=1)
    for s in ["权限与角色", "操作审计日志", "API 同步鉴权与幂等", "导出报表（Excel/PDF）"]:
        doc.add_paragraph(s, style="List Bullet")

    out = DOCS / "工作总结_GaussDB问题管理平台.docx"
    doc.save(str(out))
    print("已生成:", out)
    return out


# ---------- PowerPoint ----------
def build_pptx():
    from pptx import Presentation
    from pptx.util import Inches, Pt
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    def add_title_slide(title, subtitle=""):
        layout = prs.slide_layouts[6]  # blank
        slide = prs.slides.add_slide(layout)
        tx = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1.5))
        p = tx.text_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.name = "微软雅黑"
        if subtitle:
            tx2 = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(1))
            tx2.text_frame.paragraphs[0].text = subtitle
            tx2.text_frame.paragraphs[0].font.size = Pt(14)
            tx2.text_frame.paragraphs[0].font.name = "微软雅黑"
        return slide

    def add_content_slide(title, bullets):
        layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(layout)
        tx = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(0.8))
        tx.text_frame.paragraphs[0].text = title
        tx.text_frame.paragraphs[0].font.size = Pt(24)
        tx.text_frame.paragraphs[0].font.bold = True
        tx.text_frame.paragraphs[0].font.name = "微软雅黑"
        body = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(5.5))
        tf = body.text_frame
        tf.word_wrap = True
        for i, line in enumerate(bullets):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            p.font.size = Pt(14)
            p.font.name = "微软雅黑"
            p.space_after = Pt(6)
        return slide

    add_title_slide("GaussDB 问题管理平台", "工作小结 · 2025-02-22")

    add_content_slide("1. 项目目标", [
        "构建面向 GaussDB 运维的问题管理平台",
        "结合现网问题识别一线能力短板与产品改进方向",
        "第一期：问题管理、多源接入、产品改进跟踪、运维能力分析",
    ])

    add_content_slide("2. 技术栈与架构", [
        "后端：Python + FastAPI + SQLAlchemy",
        "数据库：GaussDB（兼容 PostgreSQL 协议）",
        "前端：Jinja2 服务端渲染 + 纯 HTML/CSS",
        "图表：纯 HTML/CSS（柱状条 + conic-gradient 饼图），不依赖 Chart.js",
    ])

    add_content_slide("3. 已完成功能模块", [
        "问题管理：CRUD、筛选、根因/状态/处理人/团队",
        "产品改进项：CRUD、与问题多对多关联、五状态流转",
        "改进看板：五列看板 + 柱状图/饼图（纯 CSS）",
        "导入问题：Excel 模板下载与批量上传",
        "填充测试数据：网页一键写入约 120 条问题、26 条改进项等",
        "人员与团队、运维能力分析（按人/团队/根因/分类 + 图表）",
    ])

    add_content_slide("4. 关键问题与修复（1）", [
        "数据库与连接：GaussDB 版本串无法解析 → 替换 PGDialect._get_server_version_info",
        "环境与配置：无 .env、编码错误 → 新增 .env、load_dotenv(encoding=\"utf-8\")、连接串与 docker-compose 一致",
        "列表/看板 500：延迟加载时会话已关闭 → 查询使用 joinedload 预加载关联",
    ])

    add_content_slide("4. 关键问题与修复（2）", [
        "图表空白：Chart.js CDN 未加载成功 → 弃用 Chart.js，改为纯 HTML/CSS 柱状条与 conic-gradient 饼图",
        "看板无数据：展示橙色提示 +「一键填充测试数据」按钮",
    ])

    add_content_slide("5. 测试数据与网页可视化", [
        "脚本 app/seed_data.py，run_seed(db) 供 Web 或命令行调用",
        "内容：约 120 条问题、26 条改进项（五状态）、5 团队、约 20 人",
        "网页入口 /import_export/seed，执行填充后结果页带问题列表/看板/分析链接",
    ])

    add_content_slide("6. 首页与看板展示优化", [
        "首页：渐变 hero、五项统计、六宫格功能卡片",
        "看板：柱状图 + 饼图（状态分布）+ 五列看板；无数据时提示与一键填充",
    ])

    add_content_slide("7. 交付物与使用方式", [
        "代码：项目目录（FastAPI、Jinja2、种子脚本）",
        "文档：README、Docker/GaussDB 安装说明",
        "运行：配置 .env → py run.py → http://127.0.0.1:8000",
        "测试数据：浏览器「填充测试数据」→ 执行填充 → 验证列表/看板/分析",
    ])

    add_content_slide("8. 建议后续可做", [
        "权限与角色（一线/主管/产品）",
        "操作审计日志",
        "API 同步鉴权与幂等（external_id）",
        "导出报表（Excel/PDF）",
    ])

    add_title_slide("谢谢", "— 以上为当日工作系统性总结 —")

    out = DOCS / "工作总结_GaussDB问题管理平台.pptx"
    prs.save(str(out))
    print("已生成:", out)
    return out


if __name__ == "__main__":
    build_docx()
    build_pptx()
    print("Word 与 PPT 已生成于 docs/ 目录。")
