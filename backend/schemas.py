from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    email: str
    password: str

class CustomerCreate(BaseModel):
    name: str
    phone: str
    email: str

class SubscriptionCreate(BaseModel):
    customer_id: int
    plan: str
    amount: float
    next_payment: date

class PaymentCreate(BaseModel):
    customer_id: int
    amount: float
    status: str