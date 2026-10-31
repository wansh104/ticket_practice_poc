from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select 
from sqlalchemy.exc import IntegrityError
from app.db import get_db
from app.schema import CustomerCreate, CustomerOut
from app.models import Customer

router = APIRouter(prefix="/customers", tags=["customers"])

@router.post("",response_model=CustomerOut, status_code=201)
def create_customer(payload: CustomerCreate, db: Session=Depends(get_db)):
  customer = Customer(**payload.model_dump())
  db.add(customer)
  try:
    db.commit()
  except IntegrityError:
    db.rollback()
    raise HTTPException(status_code=409, detail="email already exists")
  db.refresh(customer)
  return customer

@router.get("/{customer_id}", response_model=CustomerOut)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
  customer = db.get(Customer, customer_id)
  if customer is None:
    raise HTTPException(status_code=404, detail="customer not found")
  return customer




