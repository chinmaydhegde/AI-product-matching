from pydantic import BaseModel
class Product(BaseModel):
    product_id: str
    name: str
    category: str
    price: float
    image_path: str
    text: str
class MatchItem(BaseModel):
    product_id: str
    score: float
class MatchResponse(BaseModel):
    best: MatchItem
