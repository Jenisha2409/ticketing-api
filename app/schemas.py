
from pydantic import BaseModel, Field
from typing import Literal


class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=500)
    customer_name: str = Field(min_length=2, max_length=100)
    priority: Literal["Low", "Medium", "High"] = "Medium"


class TicketUpdate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=500)
    customer_name: str = Field(min_length=2, max_length=100)
    priority: Literal["Low", "Medium", "High"]
    status: Literal["Open", "In Progress", "Closed"]
