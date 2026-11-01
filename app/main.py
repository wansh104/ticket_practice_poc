from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routers import tickets,customers
from app.exceptions import TicketNotFound, CustomerNotFound, EmailExists, InvalidTransition,InvalidAPIKey


app = FastAPI()

@app.exception_handler(TicketNotFound)
async def ticket_not_found_handler(request: Request, exc: TicketNotFound):
  return JSONResponse(
    status_code=404,
    content={"error": {"code": "ticket_not_found", "message": f"Ticket {exc.ticket_id} not found"}},
  )

@app.exception_handler(InvalidAPIKey)
async def invalid_api_key_handler(request: Request, exc: InvalidAPIKey):
  return JSONResponse(
    status_code=401,
    content={"error":{"code":"invalid_api_key", "message":"Missing or invalid api key"}},
    headers={"WWW-Authenticate":"ApiKey"}
  )

@app.exception_handler(CustomerNotFound)
async def customer_not_found_handler(request: Request, exc: CustomerNotFound):
  return JSONResponse(
    status_code=404,
    content={"error":{"code":
    "customer_not_found", "message": f"Customer {exc.customer_id} not found"}}
  )

@app.exception_handler(EmailExists)
async def email_exists_handler(request: Request, exc: EmailExists):
  return JSONResponse(
    status_code=409,
    content={"error":{"code":"email_exists", "message": f"Email {exc.customer_email} already exists"}}
  )

@app.exception_handler(InvalidTransition)
async def invalid_transition_handler(request: Request, exc:InvalidTransition):
  return JSONResponse(
    status_code=409,
    content={"error":{"code":"invalid transition",
    "message":f"Transition from {exc.curr_status.value}to {exc.req_status.value} not allowed"}}
  )







app.include_router(tickets.router)
app.include_router(customers.router)

