# -*- coding: utf-8 -*-
from collections import defaultdict
from fastapi import APIRouter, Depends, Request, Query
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import Problem, Person, Team, ProductImprovement
from app.templating import templates

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/", response_class=HTMLResponse)
def analytics_page(request: Request, db: Session = Depends(get_db)):
    # 按人统计问题数
    by_handler = (
        db.query(Person.name, func.count(Problem.id).label("cnt"))
        .outerjoin(Problem, Problem.handler_id == Person.id)
        .group_by(Person.id, Person.name)
        .all()
    )
    # 按团队统计
    by_team = (
        db.query(Team.name, func.count(Problem.id).label("cnt"))
        .outerjoin(Problem, Problem.team_id == Team.id)
        .group_by(Team.id, Team.name)
        .all()
    )
    # 根因分布
    root_cause_counts = (
        db.query(Problem.root_cause, func.count(Problem.id))
        .filter(Problem.root_cause.isnot(None), Problem.root_cause != "")
        .group_by(Problem.root_cause)
        .all()
    )
    # 分类分布
    category_counts = (
        db.query(Problem.category, func.count(Problem.id))
        .filter(Problem.category.isnot(None), Problem.category != "")
        .group_by(Problem.category)
        .all()
    )
    # 供 Chart.js 使用的 JSON 友好结构
    chart_handler = {"labels": [r[0] or "未指定" for r in by_handler], "data": [int(r[1]) for r in by_handler]}
    chart_team = {"labels": [r[0] or "未指定" for r in by_team], "data": [int(r[1]) for r in by_team]}
    chart_root = {"labels": [r[0] for r in root_cause_counts], "data": [int(r[1]) for r in root_cause_counts]}
    chart_category = {"labels": [r[0] for r in category_counts], "data": [int(r[1]) for r in category_counts]}
    return templates.TemplateResponse(
        "analytics/dashboard.html",
        {
            "request": request,
            "by_handler": by_handler,
            "by_team": by_team,
            "root_cause_counts": root_cause_counts,
            "category_counts": category_counts,
            "chart_handler": chart_handler,
            "chart_team": chart_team,
            "chart_root": chart_root,
            "chart_category": chart_category,
        },
    )
