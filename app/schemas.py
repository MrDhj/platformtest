# -*- coding: utf-8 -*-
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


# ---------- 问题 ----------
class ProblemBase(BaseModel):
    title: str
    description: Optional[str] = None
    occurred_at: Optional[datetime] = None
    discovered_by: Optional[str] = None
    category: Optional[str] = None
    root_cause: Optional[str] = None
    status: str = "open"
    handler_id: Optional[int] = None
    team_id: Optional[int] = None
    resolution_hours: Optional[float] = None
    resolved_at: Optional[datetime] = None


class ProblemCreate(ProblemBase):
    improvement_ids: Optional[List[int]] = None


class ProblemUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    occurred_at: Optional[datetime] = None
    discovered_by: Optional[str] = None
    category: Optional[str] = None
    root_cause: Optional[str] = None
    status: Optional[str] = None
    handler_id: Optional[int] = None
    team_id: Optional[int] = None
    resolution_hours: Optional[float] = None
    resolved_at: Optional[datetime] = None
    improvement_ids: Optional[List[int]] = None


class ProblemInList(BaseModel):
    id: int
    title: str
    status: str
    root_cause: Optional[str] = None
    handler_id: Optional[int] = None
    team_id: Optional[int] = None
    occurred_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ProblemDetail(ProblemBase):
    id: int
    created_at: datetime
    updated_at: datetime
    improvement_ids: List[int] = []

    class Config:
        from_attributes = True


# ---------- 产品改进项 ----------
class ProductImprovementBase(BaseModel):
    defect_id: Optional[str] = None
    title: str
    description: Optional[str] = None
    status: str = "pending"
    owner: Optional[str] = None
    closed_at: Optional[datetime] = None


class ProductImprovementCreate(ProductImprovementBase):
    problem_ids: Optional[List[int]] = None


class ProductImprovementUpdate(BaseModel):
    defect_id: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    owner: Optional[str] = None
    closed_at: Optional[datetime] = None
    problem_ids: Optional[List[int]] = None


class ProductImprovementInList(BaseModel):
    id: int
    title: str
    status: str
    defect_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ProductImprovementDetail(ProductImprovementBase):
    id: int
    created_at: datetime
    updated_at: datetime
    problem_ids: List[int] = []

    class Config:
        from_attributes = True


# ---------- 人员 / 团队 ----------
class TeamBase(BaseModel):
    name: str


class TeamCreate(TeamBase):
    pass


class TeamInList(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class PersonBase(BaseModel):
    name: str
    team_id: Optional[int] = None


class PersonCreate(PersonBase):
    pass


class PersonInList(BaseModel):
    id: int
    name: str
    team_id: Optional[int] = None

    class Config:
        from_attributes = True
