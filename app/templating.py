# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime, date
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR.parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


def _format_datetime(value):
    """安全格式化日期时间，避免模板中 strftime 报错。"""
    if value is None:
        return "-"
    if isinstance(value, (datetime, date)):
        return value.strftime("%Y-%m-%d %H:%M")
    return str(value)[:16] if value else "-"


templates.env.filters["format_datetime"] = _format_datetime
templates.env.filters["tojson"] = lambda x: json.dumps(x, ensure_ascii=False)
