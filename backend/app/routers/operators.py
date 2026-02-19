from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from app.database import get_session
from app.models import Operator
from app.schemas import OperatorIn, OperatorOut

router = APIRouter(prefix="/api/operators", tags=["operators"])


@router.get("/", response_model=list[OperatorOut])
def list_operators(session: Session = Depends(get_session)):
    return session.exec(select(Operator).order_by(Operator.name)).all()


@router.get("/{operator_id}", response_model=OperatorOut)
def get_operator(operator_id: int, session: Session = Depends(get_session)):
    obj = session.get(Operator, operator_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Operator not found")
    return obj


@router.post("/", response_model=OperatorOut, status_code=201)
def create_operator(data: OperatorIn, session: Session = Depends(get_session)):
    obj = Operator.model_validate(data)
    session.add(obj)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Operator already exists")
    session.refresh(obj)
    return obj


@router.put("/{operator_id}", response_model=OperatorOut)
def update_operator(operator_id: int, data: OperatorIn, session: Session = Depends(get_session)):
    obj = session.get(Operator, operator_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Operator not found")
    for key, value in data.model_dump().items():
        setattr(obj, key, value)
    session.commit()
    session.refresh(obj)
    return obj


@router.delete("/{operator_id}", status_code=204)
def delete_operator(operator_id: int, session: Session = Depends(get_session)):
    obj = session.get(Operator, operator_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Operator not found")
    session.delete(obj)
    session.commit()
