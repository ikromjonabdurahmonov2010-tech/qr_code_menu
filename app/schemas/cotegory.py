from pydantic import BaseModel


class CreateCotegory(BaseModel):
    name: str
    description: str


class UpdateCotegory(CreateCotegory):
    pass

class PutCotegory(CreateCotegory):
    pass

class DeleteCotegory(CreateCotegory):
    pass