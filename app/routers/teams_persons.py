# -*- coding: utf-8 -*-
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Person, Team
from app.schemas import TeamCreate, TeamInList, PersonCreate, PersonInList
from app.templating import templates

router = APIRouter(prefix="/teams", tags=["teams"])


@router.get("/", response_class=HTMLResponse)
def list_page(request: Request, db: Session = Depends(get_db)):
    teams = db.query(Team).all()
    persons = db.query(Person).options(joinedload(Person.team)).all()
    return templates.TemplateResponse(
        "teams/list.html",
        {"request": request, "teams": teams, "persons": persons},
    )


@router.post("/api/teams", response_model=TeamInList)
def create_team(body: TeamCreate, db: Session = Depends(get_db)):
    t = Team(name=body.name)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t


@router.post("/api/persons", response_model=PersonInList)
def create_person(body: PersonCreate, db: Session = Depends(get_db)):
    p = Person(name=body.name, team_id=body.team_id)
    db.add(p)
    db.commit()
    db.refresh(p)
    return p
