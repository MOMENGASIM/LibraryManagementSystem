from pydantic import BaseModel, ConfigDict


class BookCreate(BaseModel):
    title: str
    author: str
    isbn: str

class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str
    isbn: str
    is_available:bool

class BookUpdate(BaseModel):
    title: str
    author: str
    isbn: str


class MemberCreate(BaseModel):
    name : str
    email :str

class MemberResponse(BaseModel):
    model_config = ConfigDict(from_attributes= True)
    id : int
    name : str
    email : str
    is_active : bool


class MemberUpdate (BaseModel):

    name : str
    email: str
