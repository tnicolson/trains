from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database import get_session
from app.models import Train
from app.schemas import TrainIn, TrainOut

router = APIRouter(prefix="/api/trains", tags=["trains"])


@router.get("/", response_model=list[TrainOut])
def list_trains(session: Session = Depends(get_session)):
    trains = session.exec(select(Train)).all()
    return trains


@router.get("/{train_id}", response_model=TrainOut)
def get_train(train_id: int, session: Session = Depends(get_session)):
    train = session.get(Train, train_id)
    if not train:
        raise HTTPException(status_code=404, detail="Train not found")
    return train


@router.post("/", response_model=TrainOut, status_code=201)
def create_train(data: TrainIn, session: Session = Depends(get_session)):
    train = Train.model_validate(data)
    session.add(train)
    session.commit()
    session.refresh(train)
    return train


@router.put("/{train_id}", response_model=TrainOut)
def update_train(train_id: int, data: TrainIn, session: Session = Depends(get_session)):
    train = session.get(Train, train_id)
    if not train:
        raise HTTPException(status_code=404, detail="Train not found")
    for key, value in data.model_dump().items():
        setattr(train, key, value)
    session.commit()
    session.refresh(train)
    return train


@router.delete("/{train_id}", status_code=204)
def delete_train(train_id: int, session: Session = Depends(get_session)):
    train = session.get(Train, train_id)
    if not train:
        raise HTTPException(status_code=404, detail="Train not found")
    session.delete(train)
    session.commit()
