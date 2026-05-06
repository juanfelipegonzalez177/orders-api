from __future__ import annotations
from pydantic import BaseModel
from typing import Optional

class Supplier(BaseModel):
    id: int
    companyName: str
    contactName: str
    contactTitle: str
    city: str
    country: str
    phone: str
    fax: Optional[str] = None

class Product(BaseModel):
    id: int
    productName: str
    unitPrice: float
    package: str
    isDiscontinued: bool = False
    supplier: Supplier