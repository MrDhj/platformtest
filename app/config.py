# -*- coding: utf-8 -*-
import os
from dotenv import load_dotenv

# 明确按 UTF-8 读取 .env，避免 Windows 下默认编码导致 UnicodeDecodeError
load_dotenv(encoding="utf-8")

# OpenGauss 兼容 PostgreSQL 协议，使用 postgresql 驱动即可
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://gaussdb:Password@123@localhost:15400/postgres"
)
SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production")
