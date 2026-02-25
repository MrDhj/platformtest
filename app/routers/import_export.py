# -*- coding: utf-8 -*-
from io import BytesIO
from fastapi import APIRouter, Depends, UploadFile, File, Request
from fastapi.responses import StreamingResponse, HTMLResponse
from sqlalchemy.orm import Session
import pandas as pd

from app.database import get_db
from app.models import Problem, Person, Team
from app.templating import templates
from app.seed_data import run_seed

router = APIRouter(prefix="/import_export", tags=["import_export"])


@router.get("/", response_class=HTMLResponse)
def import_page(request: Request):
    return templates.TemplateResponse("import_export/import.html", {"request": request})


@router.get("/seed", response_class=HTMLResponse)
def seed_page(request: Request, run: str = None, db: Session = Depends(get_db)):
    """测试数据填充：页内展示入口，run=1 时执行填充并显示结果（网页可视化）。"""
    if run == "1":
        try:
            result = run_seed(db)
            return templates.TemplateResponse(
                "import_export/seed_result.html",
                {"request": request, "result": result, "error": None},
            )
        except Exception as e:
            return templates.TemplateResponse(
                "import_export/seed_result.html",
                {"request": request, "result": None, "error": str(e)},
            )
    return templates.TemplateResponse("import_export/seed.html", {"request": request})


@router.get("/template")
def download_template():
    """下载问题导入模板 Excel"""
    df = pd.DataFrame(columns=[
        "title", "description", "occurred_at", "discovered_by", "category", "root_cause",
        "status", "handler_name", "team_name", "resolution_hours"
    ])
    df.loc[0] = [
        "示例：实例无法连接", "描述", "2024-01-01 10:00:00", "监控告警", "连接类", "产品缺陷",
        "open", "张三", "华东团队", 2.5
    ]
    buf = BytesIO()
    df.to_excel(buf, index=False)
    buf.seek(0)
    return StreamingResponse(
        buf,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=problem_import_template.xlsx"},
    )


@router.post("/upload")
def upload_problems(db: Session = Depends(get_db), file: UploadFile = File(...)):
    """上传 Excel 导入问题"""
    if not file.filename or not file.filename.lower().endswith((".xlsx", ".xls")):
        return {"ok": False, "error": "请上传 Excel 文件 (.xlsx)"}
    try:
        content = file.file.read()
        df = pd.read_excel(BytesIO(content))
    except Exception as e:
        return {"ok": False, "error": str(e)}
    created = 0
    errors = []
    teams = {t.name: t.id for t in db.query(Team).all()}
    persons = {(p.name, p.team_id): p.id for p in db.query(Person).all()}
    for i, row in df.iterrows():
        try:
            title = str(row.get("title", "")).strip()
            if not title:
                continue
            handler_id = None
            team_id = None
            team_name = str(row.get("team_name", "")).strip()
            handler_name = str(row.get("handler_name", "")).strip()
            if team_name and team_name in teams:
                team_id = teams[team_name]
            for (pname, tid), pid in persons.items():
                if pname == handler_name and (tid == team_id or not handler_name):
                    handler_id = pid
                    break
            occurred_at = row.get("occurred_at")
            if pd.isna(occurred_at):
                occurred_at = None
            elif hasattr(occurred_at, "to_pydatetime"):
                occurred_at = occurred_at.to_pydatetime()
            p = Problem(
                title=title,
                description=str(row.get("description", "")) if pd.notna(row.get("description")) else None,
                occurred_at=occurred_at,
                discovered_by=str(row.get("discovered_by", "")) if pd.notna(row.get("discovered_by")) else None,
                category=str(row.get("category", "")) if pd.notna(row.get("category")) else None,
                root_cause=str(row.get("root_cause", "")) if pd.notna(row.get("root_cause")) else None,
                status=str(row.get("status", "open")).strip() or "open",
                handler_id=handler_id,
                team_id=team_id,
                resolution_hours=float(row["resolution_hours"]) if pd.notna(row.get("resolution_hours")) else None,
            )
            db.add(p)
            created += 1
        except Exception as e:
            errors.append({"row": i + 2, "error": str(e)})
    db.commit()
    return {"ok": True, "created": created, "errors": errors[:20]}
