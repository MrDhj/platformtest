# -*- coding: utf-8 -*-
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Problem, ProductImprovement
from app.schemas import ProductImprovementCreate, ProductImprovementUpdate, ProductImprovementInList, ProductImprovementDetail
from app.templating import templates

router = APIRouter(prefix="/improvements", tags=["product_improvements"])


def improvement_to_detail(p: ProductImprovement) -> ProductImprovementDetail:
    return ProductImprovementDetail(
        id=p.id,
        defect_id=p.defect_id,
        title=p.title,
        description=p.description,
        status=p.status,
        owner=p.owner,
        closed_at=p.closed_at,
        created_at=p.created_at,
        updated_at=p.updated_at,
        problem_ids=[x.id for x in p.problems],
    )


@router.get("/", response_class=HTMLResponse)
def list_page(request: Request, db: Session = Depends(get_db)):
    items = (
        db.query(ProductImprovement)
        .options(joinedload(ProductImprovement.problems))
        .order_by(ProductImprovement.created_at.desc())
        .all()
    )
    return templates.TemplateResponse("improvements/list.html", {"request": request, "improvements": items})


@router.get("/board", response_class=HTMLResponse)
def board_page(request: Request, db: Session = Depends(get_db)):
    items = (
        db.query(ProductImprovement)
        .options(joinedload(ProductImprovement.problems))
        .order_by(ProductImprovement.created_at.desc())
        .all()
    )
    by_status = {}
    status_labels = {"pending": "待分析", "planned": "已纳入", "in_progress": "开发中", "released": "已发布", "closed": "已闭环"}
    for s in ["pending", "planned", "in_progress", "released", "closed"]:
        by_status[s] = [i for i in items if i.status == s]
    status_order = ["pending", "planned", "in_progress", "released", "closed"]
    chart_status = {"labels": [status_labels[s] for s in status_order], "data": [len(by_status.get(s, [])) for s in status_order]}
    total_count = len(items)
    return templates.TemplateResponse(
        "improvements/board.html",
        {"request": request, "improvements": items, "by_status": by_status, "chart_status": chart_status, "total_count": total_count},
    )


@router.get("/new", response_class=HTMLResponse)
def new_page(request: Request, db: Session = Depends(get_db)):
    problems = db.query(Problem).order_by(Problem.created_at.desc()).limit(500).all()
    return templates.TemplateResponse(
        "improvements/form.html",
        {"request": request, "improvement": None, "problems": problems},
    )


@router.get("/{improvement_id}", response_class=HTMLResponse)
def detail_page(request: Request, improvement_id: int, db: Session = Depends(get_db)):
    item = (
        db.query(ProductImprovement)
        .options(joinedload(ProductImprovement.problems))
        .filter(ProductImprovement.id == improvement_id)
        .first()
    )
    if not item:
        raise HTTPException(status_code=404, detail="Improvement not found")
    problems = db.query(Problem).all()
    return templates.TemplateResponse(
        "improvements/detail.html",
        {"request": request, "improvement": item, "problems": problems},
    )


@router.get("/{improvement_id}/edit", response_class=HTMLResponse)
def edit_page(request: Request, improvement_id: int, db: Session = Depends(get_db)):
    item = (
        db.query(ProductImprovement)
        .options(joinedload(ProductImprovement.problems))
        .filter(ProductImprovement.id == improvement_id)
        .first()
    )
    if not item:
        raise HTTPException(status_code=404, detail="Improvement not found")
    problems = db.query(Problem).all()
    return templates.TemplateResponse(
        "improvements/form.html",
        {"request": request, "improvement": item, "problems": problems},
    )


@router.post("/api", response_model=ProductImprovementDetail)
def create_api(body: ProductImprovementCreate, db: Session = Depends(get_db)):
    p = ProductImprovement(
        defect_id=body.defect_id,
        title=body.title,
        description=body.description,
        status=body.status,
        owner=body.owner,
        closed_at=body.closed_at,
    )
    db.add(p)
    db.commit()
    db.refresh(p)
    if body.problem_ids:
        for pid in body.problem_ids:
            prob = db.get(Problem, pid)
            if prob:
                p.problems.append(prob)
        db.commit()
        db.refresh(p)
    return improvement_to_detail(p)


@router.get("/api/{improvement_id}", response_model=ProductImprovementDetail)
def get_api(improvement_id: int, db: Session = Depends(get_db)):
    p = db.get(ProductImprovement, improvement_id)
    if not p:
        raise HTTPException(status_code=404, detail="Improvement not found")
    return improvement_to_detail(p)


@router.put("/api/{improvement_id}", response_model=ProductImprovementDetail)
def update_api(improvement_id: int, body: ProductImprovementUpdate, db: Session = Depends(get_db)):
    p = db.get(ProductImprovement, improvement_id)
    if not p:
        raise HTTPException(status_code=404, detail="Improvement not found")
    for k, v in body.model_dump(exclude_unset=True).items():
        if k == "problem_ids":
            p.problems.clear()
            for pid in (v or []):
                prob = db.get(Problem, pid)
                if prob:
                    p.problems.append(prob)
        else:
            setattr(p, k, v)
    db.commit()
    db.refresh(p)
    return improvement_to_detail(p)


@router.delete("/api/{improvement_id}")
def delete_api(improvement_id: int, db: Session = Depends(get_db)):
    p = db.get(ProductImprovement, improvement_id)
    if not p:
        raise HTTPException(status_code=404, detail="Improvement not found")
    db.delete(p)
    db.commit()
    return {"ok": True}
