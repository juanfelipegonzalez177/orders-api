from pydantic import BaseModel
from models.product import Product

class OrderItem(BaseModel):
    id: int
    product: Product
    unitPrice: float
    quantity: int