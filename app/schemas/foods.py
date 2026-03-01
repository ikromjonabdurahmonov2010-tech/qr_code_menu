from pydantic import BaseModel, Field


class CreateFood(BaseModel):
    name: str
    price: int = Field(gt=0)
    image: str
    cotegory_id: int = Field(gt=0)


class UpdateFoods(CreateFood):
    pass

class PutFoods(CreateFood):
    pass

class DeleteFoods(CreateFood):
    pass