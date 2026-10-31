from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select 
from app.db import get_db
from app.schema import TicketOut, TicketCreate, TicketUpdate, NoteCreate, NoteOut
from app.models import Ticket, Customer, TicketStatus, Priority, TicketNote

router = APIRouter(prefix="/tickets", tags=["tickets"])

@router.post("", response_model=TicketOut, status_code=201)
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)):
  customer = db.get(Customer, payload.customer_id)
  if customer is None:
    raise HTTPException(status_code=404, detail="customer not found")
  ticket = Ticket(**payload.model_dump())
  db.add(ticket)
  db.commit()
  db.refresh(ticket)
  return ticket

@router.get("/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
  ticket = db.get(Ticket, ticket_id)
  if ticket is None:
    raise HTTPException(status_code=404, detail="ticket not found")
  return ticket

@router.get("",response_model=list[TicketOut])
def list_tickets(status: TicketStatus | None = None, limit: int = 10, offset: int = 0, priority: Priority | None = None, db: Session=Depends(get_db)):
  query=select(Ticket)
  if status is not None:
    query=query.where(Ticket.status == status)
  if priority is not None:
    query=query.where(Ticket.priority == priority)
  query=query.order_by(Ticket.id)
  query = query.limit(limit).offset(offset)
  return db.scalars(query).all()


@router.patch("/{ticket_id}", response_model=TicketOut)
def update_ticket(ticket_id: int, payload: TicketUpdate, db: Session = Depends(get_db)):
    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="ticket not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(ticket, field, value)
    db.commit()
    db.refresh(ticket)
    return ticket

@router.delete("/{ticket_id}", status_code=204)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
   ticket = db.get(Ticket, ticket_id)
   if ticket is None:
        raise HTTPException(status_code=404, detail="ticket not found")
   db.delete(ticket)
   db.commit()

@router.post("/{ticket_id}/notes", response_model=NoteOut, status_code=201)
def create_note(ticket_id: int, payload: NoteCreate, db: Session=Depends(get_db)):
   ticket = db.get(Ticket, ticket_id)
   if ticket is None:
      raise HTTPException(status_code=404, detail="ticket not found")
   note=TicketNote(ticket_id=ticket_id, **payload.model_dump())
   db.add(note)
   db.commit()
   db.refresh(note)
   return note

@router.get("/{ticket_id}/notes", response_model=list[NoteOut])
def get_notes(ticket_id: int, db: Session=Depends(get_db)):
   ticket=db.get(Ticket, ticket_id)
   if ticket is None:
        raise HTTPException(status_code=404, detail="Order not found")
   query = select(TicketNote).where(TicketNote.ticket_id == ticket_id).order_by(TicketNote.id)
   return db.scalars(query).all()
   

   

