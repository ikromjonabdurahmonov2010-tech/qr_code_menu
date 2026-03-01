from fastapi import APIRouter, Depends
from requests import Session
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.database.connection import get_db
from app.models.cotegory import Cotegory
from app.schemas.cotegory import CreateCotegory, PutCotegory

router = APIRouter(tags=['Cotegory'], prefix='/cotegory')


@router.get("/")
def get_cotegory(db: Session = Depends(get_db)):
    # 5 ta kategoriya olish
    stmt = select(Cotegory).options(selectinload(Cotegory.foods)).limit(5)
    categories = db.execute(stmt).scalars().all()

    # Har bir kategoriya ichidagi food larni ham 5 ta bilan cheklash
    for cat in categories:
        cat.foods = cat.foods[:5]  # faqat birinchi 5 ta food

    return {
        "items": categories
    }


@router.post('/')
def create_cotegory(data: CreateCotegory, db = Depends(get_db)):
    obj = Cotegory(
        name = data.name,
        description = data.description
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put('/{cotegory_id}')
def update_cotegory(cotegory_id: int, data: PutCotegory, db=Depends(get_db)):
    cotegory = db.execute(
        select(Cotegory).where(Cotegory.id == cotegory_id)
    ).scalars().first()

    if not cotegory:
        return {'message': 'Cotegory not found ...'}

    cotegory.name = data.name,
    cotegory.description = data.description

    db.commit()
    db.refresh(cotegory)

    return cotegory

@router.delete('/')
def delete_cotegory(cotegory_id: int,db = Depends(get_db)):
    cotegory = db.execute(select(Cotegory).where(Cotegory.id ==cotegory_id)).scalars().first()
    if not cotegory:
        return {'message': 'Players not faund'}
    db.delete(cotegory)
    db.commit()
    return{'message':'Players deleted'}