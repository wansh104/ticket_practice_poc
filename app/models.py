from datetime import datetime
from sqlalchemy import String, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db import Base
import enum
from sqlalchemy import ForeignKey, Text


class Customer(Base):
  __tablename__ = "customers"

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(String(200))
  email: Mapped[str] = mapped_column(String(200), unique=True)
  created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class TicketStatus(str, enum.Enum):
  open = "open"
  in_progress = "in_progress"
  resolved = "resolved"
  closed = "closed"

class Priority(str, enum.Enum):
  low="low"
  medium="medium"
  high="high"

class Ticket(Base):
  __tablename__ = "tickets"

  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(String(200))
  description: Mapped[str] = mapped_column(Text)
  status: Mapped[TicketStatus] = mapped_column(default = TicketStatus.open )
  customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))
  priority: Mapped[Priority] = mapped_column(default=Priority.medium)
  created_at: Mapped[datetime] = mapped_column(server_default=func.now())

class TicketNote(Base):
    __tablename__ = "ticket_notes"

    id: Mapped[int] = mapped_column(primary_key=True)
    ticket_id: Mapped[int] = mapped_column(ForeignKey("tickets.id", ondelete="CASCADE"))
    author: Mapped[str] = mapped_column(String(100))
    body: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())