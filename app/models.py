# -*- coding: utf-8 -*-
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum, Float, Table
from sqlalchemy.orm import relationship
from app.database import Base

# 问题与产品改进项多对多关联表
problem_improvement = Table(
    "problem_improvement",
    Base.metadata,
    Column("problem_id", Integer, ForeignKey("problems.id", ondelete="CASCADE"), primary_key=True),
    Column("improvement_id", Integer, ForeignKey("product_improvements.id", ondelete="CASCADE"), primary_key=True),
)


class Team(Base):
    __tablename__ = "teams"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(128), nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    persons = relationship("Person", back_populates="team")


class Person(Base):
    __tablename__ = "persons"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(128), nullable=False, index=True)
    team_id = Column(Integer, ForeignKey("teams.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    team = relationship("Team", back_populates="persons")
    problems_handled = relationship("Problem", back_populates="handler", foreign_keys="Problem.handler_id")


class ProblemCategory(Base):
    """问题分类/根因枚举的配置表"""
    __tablename__ = "problem_categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(64), nullable=False, unique=True)
    kind = Column(String(32), nullable=False)  # 'category' | 'root_cause'
    created_at = Column(DateTime, default=datetime.utcnow)


class Problem(Base):
    __tablename__ = "problems"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(256), nullable=False, index=True)
    description = Column(Text, nullable=True)
    occurred_at = Column(DateTime, nullable=True)
    discovered_by = Column(String(64), nullable=True)  # 发现方式：监控/用户反馈/巡检等
    category = Column(String(64), nullable=True, index=True)  # 问题分类
    root_cause = Column(String(64), nullable=True, index=True)  # 运维误操作/产品缺陷/环境/配置/其他
    status = Column(String(32), default="open", index=True)  # open / in_progress / resolved / closed
    handler_id = Column(Integer, ForeignKey("persons.id", ondelete="SET NULL"), nullable=True)
    team_id = Column(Integer, ForeignKey("teams.id", ondelete="SET NULL"), nullable=True)
    resolution_hours = Column(Float, nullable=True)  # 处理时长（小时）
    resolved_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    handler = relationship("Person", back_populates="problems_handled", foreign_keys=[handler_id])
    team = relationship("Team", backref="problems")
    improvements = relationship(
        "ProductImprovement",
        secondary=problem_improvement,
        back_populates="problems"
    )


class ProductImprovement(Base):
    __tablename__ = "product_improvements"
    id = Column(Integer, primary_key=True, index=True)
    defect_id = Column(String(64), nullable=True, index=True)  # 缺陷单号
    title = Column(String(256), nullable=False, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(32), default="pending", index=True)  # pending / planned / in_progress / released / closed
    owner = Column(String(128), nullable=True)
    closed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    problems = relationship(
        "Problem",
        secondary=problem_improvement,
        back_populates="improvements"
    )
