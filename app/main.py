# -*- coding: utf-8 -*-
from fastapi import FastAPI, Request, Depends
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.init_db import init_db
from app.database import get_db
from app.models import Problem, ProductImprovement, Team, Person
from app.routers import problems, product_improvements, teams_persons, import_export, sync, analytics

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR.parent / "static"

app = FastAPI(title="GaussDB 问题管理平台")
from app.templating import templates

if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

app.include_router(problems.router)
app.include_router(product_improvements.router)
app.include_router(teams_persons.router)
app.include_router(import_export.router)
app.include_router(sync.router)
app.include_router(analytics.router)


@app.on_event("startup")
def startup():
    try:
        init_db()
    except Exception as e:
        print("Init DB (create tables) failed:", e)


@app.get("/")
def index(request: Request, db: Session = Depends(get_db)):
    problem_count = db.query(func.count(Problem.id)).scalar() or 0
    improvement_count = db.query(func.count(ProductImprovement.id)).scalar() or 0
    team_count = db.query(func.count(Team.id)).scalar() or 0
    person_count = db.query(func.count(Person.id)).scalar() or 0
    open_count = db.query(func.count(Problem.id)).filter(Problem.status.in_(["open", "in_progress"])).scalar() or 0
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "problem_count": problem_count,
            "improvement_count": improvement_count,
            "team_count": team_count,
            "person_count": person_count,
            "open_count": open_count,
        },
    )
