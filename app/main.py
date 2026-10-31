from fastapi import FastAPI
from app.routers import tickets,customers

app = FastAPI()

app.include_router(tickets.router)
app.include_router(customers.router)