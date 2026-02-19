from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from app.database import get_session
from app.models import Manufacturer
from app.schemas import ManufacturerIn, ManufacturerOut

router = APIRouter(prefix="/api/manufacturers", tags=["manufacturers"])


@router.get("/", response_model=list[ManufacturerOut])
def list_manufacturers(session: Session = Depends(get_session)):
    return session.exec(select(Manufacturer).order_by(Manufacturer.name)).all()


@router.get("/{manufacturer_id}", response_model=ManufacturerOut)
def get_manufacturer(manufacturer_id: int, session: Session = Depends(get_session)):
    obj = session.get(Manufacturer, manufacturer_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Manufacturer not found")
    return obj


@router.post("/", response_model=ManufacturerOut, status_code=201)
def create_manufacturer(data: ManufacturerIn, session: Session = Depends(get_session)):
    obj = Manufacturer.model_validate(data)
    session.add(obj)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Manufacturer already exists")
    session.refresh(obj)
    return obj


@router.put("/{manufacturer_id}", response_model=ManufacturerOut)
def update_manufacturer(manufacturer_id: int, data: ManufacturerIn, session: Session = Depends(get_session)):
    obj = session.get(Manufacturer, manufacturer_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Manufacturer not found")
    for key, value in data.model_dump().items():
        setattr(obj, key, value)
    session.commit()
    session.refresh(obj)
    return obj


@router.delete("/{manufacturer_id}", status_code=204)
def delete_manufacturer(manufacturer_id: int, session: Session = Depends(get_session)):
    obj = session.get(Manufacturer, manufacturer_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Manufacturer not found")
    session.delete(obj)
    session.commit()
