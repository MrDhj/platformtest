# -*- coding: utf-8 -*-
from datetime import datetime
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_

from app.database import get_db
from app.models import Problem, Person, Team, ProductImprovement, problem_improvement
from app.schemas import ProblemCreate, ProblemUpdate, ProblemInList, ProblemDetail
from app.templating import templates

router = APIRouter(prefix="/problems", tags=["problems"])


def problem_to_detail(p: Problem) -> ProblemDetail:
    return ProblemDetail(
        id=p.id,
        title=p.title,
        description=p.description,
        occurred_at=p.occurred_at,
        discovered_by=p.discovered_by,
        category=p.category,
        root_cause=p.root_cause,
        status=p.status,
        handler_id=p.handler_id,
        team_id=p.team_id,
        resolution_hours=p.resolution_hours,
        resolved_at=p.resolved_at,
        created_at=p.created_at,
        updated_at=p.updated_at,
        improvement_ids=[i.id for i in p.improvements],
    )


@router.get("/", response_class=HTMLResponse)
def list_page(request: Request, db: Session = Depends(get_db)):
    """问题列表页（前端）"""
    problems = (
        db.query(Problem)
        .options(joinedload(Problem.handler), joinedload(Problem.team), joinedload(Problem.improvements))
        .order_by(Problem.created_at.desc())
        .limit(200)
        .all()
    )
    persons = db.query(Person).all()
    teams = db.query(Team).all()
    return templates.TemplateResponse(
        "problems/list.html",
        {"request": request, "problems": problems, "persons": persons, "teams": teams},
    )


@router.get("/api", response_model=List[ProblemInList])
def list_api(
    db: Session = Depends(get_db),
    status: Optional[str] = Query(None),
    root_cause: Optional[str] = Query(None),
    handler_id: Optional[int] = Query(None),
    team_id: Optional[int] = Query(None),
    category: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
):
    q = db.query(Problem)
    if status:
        q = q.filter(Problem.status == status)
    if root_cause:
        q = q.filter(Problem.root_cause == root_cause)
    if handler_id:
        q = q.filter(Problem.handler_id == handler_id)
    if team_id:
        q = q.filter(Problem.team_id == team_id)
    if category:
        q = q.filter(Problem.category == category)
    items = q.order_by(Problem.created_at.desc()).offset(skip).limit(limit).all()
    return items


@router.get("/new", response_class=HTMLResponse)
def new_page(request: Request, db: Session = Depends(get_db)):
    persons = db.query(Person).all()
    teams = db.query(Team).all()
    improvements = db.query(ProductImprovement).all()
    return templates.TemplateResponse(
        "problems/form.html",
        {"request": request, "problem": None, "persons": persons, "teams": teams, "improvements": improvements},
    )


@router.get("/{problem_id}", response_class=HTMLResponse)
def detail_page(request: Request, problem_id: int, db: Session = Depends(get_db)):
    problem = (
        db.query(Problem)
        .options(joinedload(Problem.handler), joinedload(Problem.team), joinedload(Problem.improvements))
        .filter(Problem.id == problem_id)
        .first()
    )
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    persons = db.query(Person).all()
    teams = db.query(Team).all()
    improvements = db.query(ProductImprovement).all()
    return templates.TemplateResponse(
        "problems/detail.html",
        {"request": request, "problem": problem, "persons": persons, "teams": teams, "improvements": improvements},
    )


@router.get("/{problem_id}/edit", response_class=HTMLResponse)
def edit_page(request: Request, problem_id: int, db: Session = Depends(get_db)):
    problem = (
        db.query(Problem)
        .options(joinedload(Problem.handler), joinedload(Problem.team), joinedload(Problem.improvements))
        .filter(Problem.id == problem_id)
        .first()
    )
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    persons = db.query(Person).all()
    teams = db.query(Team).all()
    improvements = db.query(ProductImprovement).all()
    return templates.TemplateResponse(
        "problems/form.html",
        {"request": request, "problem": problem, "persons": persons, "teams": teams, "improvements": improvements},
    )


@router.post("/api", response_model=ProblemDetail)
def create_api(body: ProblemCreate, db: Session = Depends(get_db)):
    p = Problem(
        title=body.title,
        description=body.description,
        occurred_at=body.occurred_at,
        discovered_by=body.discovered_by,
        category=body.category,
        root_cause=body.root_cause,
        status=body.status,
        handler_id=body.handler_id,
        team_id=body.team_id,
        resolution_hours=body.resolution_hours,
        resolved_at=body.resolved_at,
    )
    db.add(p)
    db.commit()
    db.refresh(p)
    if body.improvement_ids:
        for iid in body.improvement_ids:
            imp = db.get(ProductImprovement, iid)
            if imp:
                p.improvements.append(imp)
        db.commit()
        db.refresh(p)
    return problem_to_detail(p)


@router.get("/api/{problem_id}", response_model=ProblemDetail)
def get_api(problem_id: int, db: Session = Depends(get_db)):
    p = db.get(Problem, problem_id)
    if not p:
        raise HTTPException(status_code=404, detail="Problem not found")
    return problem_to_detail(p)


@router.put("/api/{problem_id}", response_model=ProblemDetail)
def update_api(problem_id: int, body: ProblemUpdate, db: Session = Depends(get_db)):
    p = db.get(Problem, problem_id)
    if not p:
        raise HTTPException(status_code=404, detail="Problem not found")
    for k, v in body.model_dump(exclude_unset=True).items():
        if k == "improvement_ids":
            p.improvements.clear()
            for iid in (v or []):
                imp = db.get(ProductImprovement, iid)
                if imp:
                    p.improvements.append(imp)
        else:
            setattr(p, k, v)
    db.commit()
    db.refresh(p)
    return problem_to_detail(p)


@router.delete("/api/{problem_id}")
def delete_api(problem_id: int, db: Session = Depends(get_db)):
    p = db.get(Problem, problem_id)
    if not p:
        raise HTTPException(status_code=404, detail="Problem not found")
    db.delete(p)
    db.commit()
    return {"ok": True}
