# -*- coding: utf-8 -*-
import re
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.dialects.postgresql.base import PGDialect
from app.config import DATABASE_URL


def _get_server_version_info_opengauss(self, connection):
    """兼容 OpenGauss 版本串：SQLAlchemy 默认只识别 PostgreSQL 格式，OpenGauss 返回形如
    (openGauss 7.0.0-RC1 build ...) 的字符串，需在此解析或返回兼容版本号。"""
    v = connection.exec_driver_sql("select pg_catalog.version()").scalar()
    if not v:
        return (12, 0)
    # OpenGauss 格式: (openGauss 7.0.0-RC1 ...)
    m = re.search(r"openGauss\s+(\d+)\.(\d+)\.(\d+)", v, re.I)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    # 标准 PostgreSQL/EnterpriseDB，走原有逻辑
    try:
        return self._get_server_version_info_orig(connection)
    except AssertionError:
        return (12, 0)


# 保存并替换 PGDialect 的版本检测，以支持 OpenGauss
PGDialect._get_server_version_info_orig = PGDialect._get_server_version_info
PGDialect._get_server_version_info = _get_server_version_info_opengauss

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
