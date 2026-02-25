# -*- coding: utf-8 -*-
"""
生成「问题管理平台介绍」PPT（文字 + 简单架构/流程图）。
运行：在项目根目录执行  py scripts/build_platform_intro_ppt.py
输出：docs/问题管理平台介绍.pptx
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DOCS.mkdir(exist_ok=True)

# 配色
BLUE = RGBColor(0x39, 0x49, 0xAB)
LIGHT_BLUE = RGBColor(0x9F, 0xA8, 0xDA)
GRAY = RGBColor(0x75, 0x75, 0x75)


def add_title_slide(prs, title, subtitle=""):
    layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(layout)
    tx = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(9), Inches(1.2))
    p = tx.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.name = "微软雅黑"
    p.font.color.rgb = BLUE
    if subtitle:
        tx2 = slide.shapes.add_textbox(Inches(0.5), Inches(3.6), Inches(9), Inches(0.8))
        tx2.text_frame.paragraphs[0].text = subtitle
        tx2.text_frame.paragraphs[0].font.size = Pt(16)
        tx2.text_frame.paragraphs[0].font.name = "微软雅黑"
        tx2.text_frame.paragraphs[0].font.color.rgb = GRAY
    return slide


def add_content_slide(prs, title, bullets):
    layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(layout)
    tx = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(9), Inches(0.7))
    tx.text_frame.paragraphs[0].text = title
    tx.text_frame.paragraphs[0].font.size = Pt(24)
    tx.text_frame.paragraphs[0].font.bold = True
    tx.text_frame.paragraphs[0].font.name = "微软雅黑"
    tx.text_frame.paragraphs[0].font.color.rgb = BLUE
    body = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = body.text_frame
    tf.word_wrap = True
    for i, line in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(14)
        p.font.name = "微软雅黑"
        p.space_after = Pt(8)
    return slide


def add_architecture_slide(prs):
    """技术架构：简单框图（浏览器 -> FastAPI -> GaussDB）"""
    layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(layout)
    # 标题
    tx = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(9), Inches(0.7))
    tx.text_frame.paragraphs[0].text = "技术架构"
    tx.text_frame.paragraphs[0].font.size = Pt(24)
    tx.text_frame.paragraphs[0].font.bold = True
    tx.text_frame.paragraphs[0].font.name = "微软雅黑"
    tx.text_frame.paragraphs[0].font.color.rgb = BLUE
    # 三个方框
    w, h = Inches(2.2), Inches(1.4)
    y = Inches(2.2)
    box1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y, w, h)
    box1.fill.solid()
    box1.fill.fore_color.rgb = LIGHT_BLUE
    box1.line.color.rgb = BLUE
    tf1 = box1.text_frame
    tf1.paragraphs[0].text = "浏览器\n(Jinja2 页面)"
    tf1.paragraphs[0].font.size = Pt(12)
    tf1.paragraphs[0].font.name = "微软雅黑"
    tf1.paragraphs[0].alignment = 1  # center

    box2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3.9), y, w, h)
    box2.fill.solid()
    box2.fill.fore_color.rgb = LIGHT_BLUE
    box2.line.color.rgb = BLUE
    tf2 = box2.text_frame
    tf2.paragraphs[0].text = "FastAPI\n(Python 后端)"
    tf2.paragraphs[0].font.size = Pt(12)
    tf2.paragraphs[0].font.name = "微软雅黑"
    tf2.paragraphs[0].alignment = 1

    box3 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7), y, w, h)
    box3.fill.solid()
    box3.fill.fore_color.rgb = LIGHT_BLUE
    box3.line.color.rgb = BLUE
    tf3 = box3.text_frame
    tf3.paragraphs[0].text = "GaussDB\n(数据库)"
    tf3.paragraphs[0].font.size = Pt(12)
    tf3.paragraphs[0].font.name = "微软雅黑"
    tf3.paragraphs[0].alignment = 1

    # 箭头
    arrow1 = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(3.05), Inches(2.85), Inches(0.7), Inches(0.4))
    arrow1.fill.solid()
    arrow1.fill.fore_color.rgb = BLUE
    arrow2 = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.15), Inches(2.85), Inches(0.7), Inches(0.4))
    arrow2.fill.solid()
    arrow2.fill.fore_color.rgb = BLUE

    # 说明文字
    note = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(2.2))
    tn = note.text_frame
    tn.paragraphs[0].text = "• 后端：Python + FastAPI + SQLAlchemy"
    tn.paragraphs[0].font.size = Pt(13)
    tn.paragraphs[0].font.name = "微软雅黑"
    tn.add_paragraph().text = "• 前端：Jinja2 服务端渲染 + 纯 HTML/CSS，图表不依赖 Chart.js"
    tn.paragraphs[1].font.size = Pt(13)
    tn.paragraphs[1].font.name = "微软雅黑"
    tn.add_paragraph().text = "• 数据库：GaussDB（兼容 PostgreSQL 协议）"
    tn.paragraphs[2].font.size = Pt(13)
    tn.paragraphs[2].font.name = "微软雅黑"
    return slide


def add_module_diagram_slide(prs):
    """功能模块：六个模块框图"""
    layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(layout)
    tx = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(9), Inches(0.7))
    tx.text_frame.paragraphs[0].text = "功能模块总览"
    tx.text_frame.paragraphs[0].font.size = Pt(24)
    tx.text_frame.paragraphs[0].font.bold = True
    tx.text_frame.paragraphs[0].font.name = "微软雅黑"
    tx.text_frame.paragraphs[0].font.color.rgb = BLUE

    modules = [
        ("问题管理", "CRUD、筛选、根因/状态/处理人"),
        ("产品改进项", "CRUD、与问题关联、五状态流转"),
        ("改进看板", "五列看板 + 柱状图/饼图"),
        ("导入问题", "Excel 模板与批量上传"),
        ("人员与团队", "团队/人员维护"),
        ("运维能力分析", "按人/团队/根因/分类 + 图表"),
    ]
    box_w, box_h = Inches(2.8), Inches(1.3)
    start_x, start_y = Inches(0.5), Inches(1.3)
    gap_x, gap_y = Inches(0.25), Inches(0.2)
    for i, (name, desc) in enumerate(modules):
        row, col = i // 3, i % 3
        x = start_x + col * (box_w + gap_x)
        y = start_y + row * (box_h + gap_y)
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, box_w, box_h)
        box.fill.solid()
        box.fill.fore_color.rgb = LIGHT_BLUE
        box.line.color.rgb = BLUE
        tf = box.text_frame
        tf.paragraphs[0].text = name
        tf.paragraphs[0].font.size = Pt(13)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.name = "微软雅黑"
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.name = "微软雅黑"
    return slide


def add_flow_slide(prs):
    """数据与使用流程：问题录入 -> 分析 -> 改进跟踪"""
    layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(layout)
    tx = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(9), Inches(0.7))
    tx.text_frame.paragraphs[0].text = "典型使用流程"
    tx.text_frame.paragraphs[0].font.size = Pt(24)
    tx.text_frame.paragraphs[0].font.bold = True
    tx.text_frame.paragraphs[0].font.name = "微软雅黑"
    tx.text_frame.paragraphs[0].font.color.rgb = BLUE

    steps = [
        ("问题录入", "人工/Excel/API"),
        ("问题管理", "筛选、根因、关联改进项"),
        ("运维能力分析", "按人/团队/根因+图表"),
        ("产品改进跟踪", "看板、状态、关联问题"),
    ]
    step_w, step_h = Inches(2.1), Inches(1.2)
    y = Inches(2)
    gap = Inches(0.35)
    for i, (name, desc) in enumerate(steps):
        x = Inches(0.5) + i * (step_w + gap)
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, step_w, step_h)
        box.fill.solid()
        box.fill.fore_color.rgb = LIGHT_BLUE
        box.line.color.rgb = BLUE
        tf = box.text_frame
        tf.paragraphs[0].text = name
        tf.paragraphs[0].font.size = Pt(12)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.name = "微软雅黑"
        tf.add_paragraph().text = desc
        tf.paragraphs[1].font.size = Pt(9)
        tf.paragraphs[1].font.name = "微软雅黑"
        if i < len(steps) - 1:
            ar = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x + step_w + Inches(0.1), y + step_h/2 - Inches(0.15), Inches(0.35), Inches(0.3))
            ar.fill.solid()
            ar.fill.fore_color.rgb = BLUE
    return slide


def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    add_title_slide(prs, "GaussDB 问题管理平台", "问题统一管理 · 能力分析 · 产品改进跟踪")

    add_content_slide(prs, "建设目标", [
        "构建面向 GaussDB 运维的「问题管理平台」，结合现网问题：",
        "• 识别一线运维能力不足及改进方向（按人/团队/根因统计）",
        "• 识别产品能力持续改进（问题关联改进项、改进项状态与看板）",
        "第一期覆盖：问题管理、多源接入、产品改进跟踪、运维能力分析。",
    ])

    add_architecture_slide(prs)

    add_module_diagram_slide(prs)

    add_content_slide(prs, "问题管理", [
        "问题 CRUD、列表筛选（状态/根因/处理人/团队/分类）",
        "新建/编辑：标题、描述、发生时间、发现方式、分类、根因、状态、处理人、团队、处理时长",
        "支持关联多个「产品改进项」，便于追溯产品侧改进",
        "多源接入：人工录入、Excel 批量导入、API 同步（POST /sync/problem）",
    ])

    add_content_slide(prs, "产品改进与看板", [
        "产品改进项 CRUD，与问题多对多关联",
        "状态流转：待分析 → 已纳入 → 开发中 → 已发布 → 已闭环",
        "改进看板：五列看板 + 柱状图/饼图（状态分布），纯 HTML/CSS 渲染",
        "支持「填充测试数据」一键写入约 26 条改进项、120 条问题等",
    ])

    add_content_slide(prs, "运维能力分析", [
        "按处理人统计问题数（柱状图 + 表格）",
        "按团队统计问题数（柱状图 + 表格）",
        "根因分布（饼图 + 表格）：区分运维误操作、产品缺陷、环境、配置等",
        "问题分类分布（饼图 + 表格）",
        "图表均为纯 HTML/CSS，不依赖外部脚本，便于内网部署",
    ])

    add_content_slide(prs, "数据接入方式", [
        "人工录入：在「问题列表」新建/编辑问题",
        "Excel 导入：下载模板、填写后上传，支持 handler_name/team_name 匹配人员与团队",
        "API 同步：POST /sync/problem，JSON 传入 title、description、occurred_at、root_cause 等，后续可扩展鉴权与幂等（external_id）",
    ])

    add_flow_slide(prs)

    add_content_slide(prs, "典型界面与入口", [
        "首页：五项统计（问题总数、待处理、改进项、团队、人员）+ 六宫格功能入口",
        "问题列表、产品改进项、改进看板、导入问题、填充测试数据、人员与团队、运维能力分析",
        "运行：配置 .env 中 DATABASE_URL（GaussDB）→ py run.py → http://127.0.0.1:8000",
    ])

    add_content_slide(prs, "小结", [
        "GaussDB 问题管理平台：问题统一管理 + 多源接入 + 产品改进跟踪 + 运维能力分析",
        "技术栈：Python + FastAPI + Jinja2 + GaussDB，图表纯 HTML/CSS",
        "支持一键填充测试数据，便于演示与验证",
    ])

    add_title_slide(prs, "谢谢", "欢迎使用与反馈")

    out = DOCS / "问题管理平台介绍.pptx"
    prs.save(str(out))
    print("已生成:", out)
    return out


if __name__ == "__main__":
    main()
