from pydantic import BaseModel
from typing import List
from models.customer import Customer
from models.order_item import OrderItem

class Order(BaseModel):
    id: int
    orderNumber: str
    orderDate: str
    totalAmount: float
    customer: Customer
    items: List[OrderItem]