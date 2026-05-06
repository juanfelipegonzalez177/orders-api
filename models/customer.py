from pydantic import BaseModel

class Customer(BaseModel):
    id: int
    firstName: str
    lastName: str
    city: str
    country: str
    phone: str