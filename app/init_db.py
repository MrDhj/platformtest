# -*- coding: utf-8 -*-
"""创建所有表；可在应用启动时或单独执行。"""
from app.database import engine, Base
from app.models import Team, Person, ProblemCategory, Problem, ProductImprovement, problem_improvement

def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Tables created.")
