from pydantic import BaseModel
class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int 

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: float
    quantity: int