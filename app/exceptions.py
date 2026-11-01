# app/exceptions.py
class TicketNotFound(Exception):
    def __init__(self, ticket_id: int):
        self.ticket_id = ticket_id

class CustomerNotFound(Exception):
    def __init__(self, customer_id: int):
        self.customer_id = customer_id

class EmailExists(Exception):
    def __init__(self, customer_email: str):
        self.customer_email = customer_email

  