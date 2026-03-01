from fastapi import FastAPI
from app.routers.cotegory import router as cotegory_router
from app.routers.foods import router as food_router

app = FastAPI(title='Qr Code Menu', docs_url='/')


app.include_router(cotegory_router)
app.include_router(food_router)