# 生成 Word 与 PPT

## 依赖

已写入项目根目录 `requirements.txt`：

- `python-docx`
- `python-pptx`

## 一、工作总结（Word + PPT）

在**项目根目录**（`d:\cursorTest`）下执行：

```bash
pip install python-docx python-pptx
py scripts/build_summary_docs.py
```

**输出**：`docs/工作总结_OpenGauss问题管理平台.docx`、`docs/工作总结_OpenGauss问题管理平台.pptx`  
内容与 `docs/工作总结_OpenGauss问题管理平台.md` 一致，用于工作汇报。

## 二、问题管理平台介绍（PPT，文字 + 图表）

在**项目根目录**下执行：

```bash
pip install python-docx python-pptx
py scripts/build_platform_intro_ppt.py
```

**输出**：`docs/问题管理平台介绍.pptx`  

**内容**：建设目标、技术架构（框图：浏览器 → FastAPI → OpenGauss）、功能模块总览（六宫格框图）、问题管理、产品改进与看板、运维能力分析、数据接入方式、典型使用流程（四步流程图）、典型界面与入口、小结。  
含简单框图与流程图，用于产品/平台介绍。
