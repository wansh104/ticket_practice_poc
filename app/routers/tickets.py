from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.schema import TicketOut, TicketCreate
from app.models import Ticket, Customer

router = APIRouter(prefix="/tickets", tags=["tickets"])

@router.post("", response_model=TicketOut, status_code=201)
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)):
  customer = db.get(Customer, payload.customer_id)
  if Customer is None:
    raise HTTPException(status_code=404, detail="customer not found")
  ticket = Ticket(**payload.model_dump())
  db.add(ticket)
  db.commit()
  db.refresh(ticket)
  return ticket
