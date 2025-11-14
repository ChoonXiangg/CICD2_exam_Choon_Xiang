# app/main.py
from typing import Optional

from contextlib import asynccontextmanager
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import engine, SessionLocal
from app.models import Base, CustomerDB, OrderDB
from app.schemas import CustomerCreate, CustomerRead, CustomerUpdate, OrderCreate, OrderRead

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (dev/exam). Prefer Alembic in production.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
    finally:
        db.close()

def commit_or_rollback(db: Session, error_msg: str):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=error_msg)

# ---- Health ----
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/customers", response_model=CustomerRead, status_code=201)
def add_customer(payload: CustomerCreate, db: Session=Depends(get_db)):
    customer = CustomerDB(**payload.model_dump())
    db.add(customer)
    commit_or_rollback(db, "Email already exists")
    db.refresh(customer)
    return customer

@app.get("/api/customers", response_model=list[CustomerRead], status_code=200)
def get_customers(db: Session=Depends(get_db)):
    stmt = select(CustomerDB).order_by(CustomerDB.id)
    return list(db.execute(stmt).scalars())

@app.get("/api/customers/{id}", response_model=CustomerRead, status_code=200)
def get_customer(id: int, db: Session=Depends(get_db)):
    customer = db.get(CustomerDB, id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return user

@app.put("/api/customers/{id}", response_model=CustomerRead, status_code=200)
def full_update_customer(id: int, payload: CustomerCreate, db: Session=Depends(get_db)):
    customer = db.get(CustomerDB, id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    update_payload = payload.model_dump()
    for key, value in update_payload.items():
        setattr(customer, key, value)
    commit_or_rollback(db, "Full update failed")
    db.refresh(customer)
    return customer

@app.patch("/api/customers/{id}", response_model=CustomerRead, status_code=200)
def partial_update_customer(id: int, payload: CustomerUpdate, db: Session=Depends(get_db)):
    customer = db.get(CustomerDB, id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    update_payload = payload.model_dump(exclude_unset=True)
    for key, value in update_payload.items():
        setattr(customer, key, value)
    commit_or_rollback(db, "Partial update failed")
    db.refresh(customer)
    return customer

@app.delete("/api/customers/{id}", status_code=204)
def delete_customer(id: int, db: Session=Depends(get_db)):
    customer = db.get(CustomerDB, id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    db.delete(customer)
    db.commit
    return None

@app.post("/api/orders", response_model=OrderRead, status_code=201)
def add_order(payload: OrderCreate, db: Session=Depends(get_db)):
    customer = db.get(CustomerDB, payload.customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    order = OrderDB(**payload.model_dump())
    db.add(order)
    commit_or_rollback(db, "Order already exists")
    db.refresh(order)
    return order

@app.get("/api/orders", response_model=list[OrderRead], status_code=200)
def get_orders(db: Session=Depends(get_db)):
    stmt = select(OrderDB).order_by(OrderDB.id)
    return list(db.execute(stmt).scalars())

@app.get("/api/orders/{id}", response_model=OrderRead, status_code=200)
def get_order(id: int, db: Session=Depends(get_db)):
    order = db.get(OrderDB, id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order