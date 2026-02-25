# -*- coding: utf-8 -*-
"""API 同步骨架：外部系统可调用此接口录入问题，后续可扩展鉴权与幂等。"""
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Problem, Person, Team

router = APIRouter(prefix="/sync", tags=["sync"])


class SyncProblemInput(BaseModel):
    title: str
    description: Optional[str] = None
    occurred_at: Optional[str] = None
    discovered_by: Optional[str] = None
    category: Optional[str] = None
    root_cause: Optional[str] = None
    external_id: Optional[str] = None  # 外部系统唯一 ID，用于幂等


@router.post("/problem")
def sync_problem(body: SyncProblemInput, db: Session = Depends(get_db)):
    """接收外部系统推送的单个问题（后续可加 API Key 鉴权、按 external_id 幂等）。"""
    # TODO: 若 body.external_id 已存在则更新而非新建
    p = Problem(
        title=body.title,
        description=body.description,
        discovered_by=body.discovered_by,
        category=body.category,
        root_cause=body.root_cause,
        status="open",
    )
    if body.occurred_at:
        try:
            from datetime import datetime
            p.occurred_at = datetime.fromisoformat(body.occurred_at.replace("Z", "+00:00"))
        except Exception:
            pass
    db.add(p)
    db.commit()
    db.refresh(p)
    return {"ok": True, "id": p.id}
