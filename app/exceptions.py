# app/exceptions.py
from app.models import TicketStatus
class TicketNotFound(Exception):
    def __init__(self, ticket_id: int):
        self.ticket_id = ticket_id

class CustomerNotFound(Exception):
    def __init__(self, customer_id: int):
        self.customer_id = customer_id

class EmailExists(Exception):
    def __init__(self, customer_email: str):
        self.customer_email = customer_email

class InvalidTransition(Exception):
    def __init__(self, curr_status: TicketStatus, req_status: TicketStatus):
        self.curr_status=curr_status
        self.req_status=req_status

class InvalidAPIKey(Exception):
    pass

  