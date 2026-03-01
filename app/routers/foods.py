from fastapi import APIRouter, Depends, Query
from requests import Session
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.database.connection import get_db
from app.models.cotegory import Cotegory
from app.models.foods import Food
from app.schemas.foods import CreateFood, PutFoods

router = APIRouter(tags=['Foods'], prefix='/foods')


@router.get("/")
def get_food(db: Session = Depends(get_db)):
    # Har doim birinchi 5 ta itemni olish
    stmt = select(Food).options(selectinload(Food.cotegory)).limit(5)
    foods = db.execute(stmt).scalars().all()

    return {
        "items": foods
    }

@router.post('/')
def create_food(data: CreateFood, db = Depends(get_db)):
    cotegory = db.execute(select(Cotegory).where(Cotegory.id == data.cotegory_id)).scalars().first()
    if not cotegory:
        return {'message': 'Cotegory not found'}
    else:
        obj = Food(
            name=data.name,
            price=data.price,
            image=data.image,
            cotegory_id=data.cotegory_id
        )
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

@router.put('/{foods_id}')
def update_foods(foods_id: int, data: PutFoods, db=Depends(get_db)):
    foods = db.execute(
        select(Food).where(Food.id == foods_id)
    ).scalars().first()

    if not foods:
        return {'message': 'Food not found ...'}

    foods.name = data.name
    foods.price = data.price
    foods.image = data.image
    foods.cotegory_id = data.cotegory_id

    db.commit()
    db.refresh(foods)

    return foods




@router.delete('/')
def delete_foods(foods_id: int,db = Depends(get_db)):
    foods = db.execute(select(Food).where(Food.id == foods_id)).scalars().first()
    if not foods:
        return {'message': 'Foods not faund'}
    db.delete(foods)
    db.commit()
    return{'message':'Foods deleted'}