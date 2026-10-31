from pydantic import BaseModel, ConfigDict, Field
from app.models import TicketStatus, Priority
from datetime import datetime

class TicketCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1) 
    priority: Priority = Priority.medium
    customer_id: int


class TicketOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    title: str
    description: str
    priority: Priority = Priority.medium
    status: TicketStatus
    created_at: datetime

class TicketUpdate(BaseModel):
    note: str | None = Field(default=None, min_length=1, max_length=500)
    status: TicketStatus | None = None

class CustomerCreate(BaseModel):
    name: str = Field(min_length=1,max_length=200)
    email: str = Field(min_length=1,max_length=200)

class CustomerOut(BaseModel):
    id: int
    name: str = Field(min_length=1,max_length=200)
    email: str = Field(min_length=1,max_length=200)
    created_at: datetime

class NoteCreate(BaseModel):
    author: str = Field(min_length=1, max_length=100)
    body: str = Field(min_length=1)

class NoteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ticket_id: int
    author: str
    body: str
    created_at: datetime

    
    