from typing import Annotated, Optional
from pydantic import BaseModel, EmailStr, Field, StringConstraints, ConfigDict
from annotated_types import Ge, Le

NameStr = Annotated[str, StringConstraints(min_length=1, max_length=100)]
CustomerSinceInt = Annotated[int, Ge(2000), Le(2100)]
OrderNumberStr = Annotated[str, StringConstraints(min_length=3, max_length=20)]
TotalCentsInt = Annotated[int, Ge(1), Le(1000000)]

class CustomerCreate(BaseModel):
    name: NameStr
    email: EmailStr
    customer_since: CustomerSinceInt

class CustomerRead(CustomerCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

class CustomerUpdate(BaseModel):
    name: Optional[NameStr] = None
    email: Optional[EmailStr] = None
    customer_since: Optional[CustomerSinceInt] = None

class OrderCreate(BaseModel):
    order_number: OrderNumberStr
    total_cents: TotalCentsInt
    customer_id: int

class OrderRead(OrderCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

class OrderReadWithCustomer(OrderRead):
    customer: CustomerRead

class OrderUpdate(BaseModel):
    order_number: Optional[OrderNumberStr] = None
    total_cents: Optional[TotalCentsInt] = None
    customer_id: Optional[int] = None