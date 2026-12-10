import models
import sqlalchemy
import os
from sqlalchemy_utils import database_exists, create_database
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

# Initialize the database engine
engine = sqlalchemy.create_engine(
    os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://postgres@localhost:5432/dotmaint",
    )
)

if not database_exists(engine.url):
    create_database(engine.url)
    print("Database created.")
else:
    print("Database already exists.")

class Base(DeclarativeBase):
    pass

class Ticket(Base):
    __tablename__ = 'tickets'
    ticket_id: Mapped[int] = mapped_column(primary_key=True)
    description: Mapped[str]
    issue: Mapped[str]
    priority: Mapped[str]
    status: Mapped[str]

def initialize_database():
    Base.metadata.create_all(engine)

def insert_ticket(ticket: models.MaintenanceTicket):
    with Session(engine) as session:
        new_ticket = Ticket(
            description=ticket.description,
            issue=ticket.issue,
            priority=ticket.priority,
            status=ticket.status
        )
        session.add(new_ticket)
        session.commit()
        return new_ticket.ticket_id  # Return the ID of the newly created ticket

def get_ticket_by_id(ticket_id: int):
    with Session(engine) as session:
        ticket = session.get(Ticket, ticket_id)
        if ticket:
            return models.MaintenanceTicket(
                ticket_id=ticket.ticket_id,
                description=ticket.description,
                issue=ticket.issue,
                priority=ticket.priority,
                status=ticket.status
            )
    return None

def get_all_tickets():
    with Session(engine) as session:
        tickets = session.query(Ticket).all()
        return [
            models.MaintenanceTicket(
                ticket_id=ticket.ticket_id,
                description=ticket.description,
                issue=ticket.issue,
                priority=ticket.priority,
                status=ticket.status
            )
            for ticket in tickets
        ]

def update_ticket(ticket_id: int, updated_ticket: models.MaintenanceTicket):
    with Session(engine) as session:
        ticket = session.get(Ticket, ticket_id)
        if ticket:
            ticket.description = updated_ticket.description
            ticket.issue = updated_ticket.issue
            ticket.priority = updated_ticket.priority
            ticket.status = updated_ticket.status
            session.commit()

def delete_ticket(ticket_id: int):
    with Session(engine) as session:
        ticket = session.get(Ticket, ticket_id)
        if ticket:
            session.delete(ticket)
            session.commit()
    