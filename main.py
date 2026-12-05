from fastapi import FastAPI, HTTPException
from models import MaintenanceTicket, Priority, Status
import sqlite3
import database as db

app = FastAPI()
db.initialize_database()


next_ticket_id = 1

@app.post("/create_ticket")
async def create_ticket(ticket: MaintenanceTicket):
    try:
        global next_ticket_id
        new_ticket = MaintenanceTicket(
            ticket_id=next_ticket_id, 
            description=ticket.description, 
            issue=ticket.issue, 
            priority=ticket.priority, 
            status=ticket.status
            )
        next_ticket_id += 1
        db.insert_ticket(new_ticket)
        print(f"Ticket created: {new_ticket.ticket_id}")
        return new_ticket
    except Exception as e:
        print(f"Error creating ticket: {e}")
        raise HTTPException(status_code=500, detail="Error creating ticket")

@app.get("/get_all_tickets")
async def get_all_tickets():
    try:
        print("Fetching all tickets")
        return db.get_all_tickets()
    except Exception as e:
        print(f"Error fetching tickets: {e}")
        raise HTTPException(status_code=500, detail="Error fetching tickets")

@app.get("/get_ticket/{ticket_id}")
async def get_ticket(ticket_id: int):
    try:
        ticket = db.get_ticket_by_id(ticket_id)
        print(f"Fetching ticket: {ticket_id}\n{ticket.get_ticket_info()}")
        return ticket
    except Exception as e:
        print(f"Error fetching ticket: {e}")
        raise HTTPException(status_code=404, detail=f"Ticket with ID {ticket_id} not found")
        
        

@app.put("/update_ticket/{ticket_id}")
async def update_ticket(ticket_id: int, updated_ticket: MaintenanceTicket):
    try:
        print(f"Updating ticket: {ticket_id}\n{updated_ticket.get_ticket_info()}")
        return db.update_ticket(ticket_id, updated_ticket)
    except Exception as e:
        print(f"Error updating ticket: {e}")
        raise HTTPException(status_code=404, detail=f"Ticket with ID {ticket_id} not found")

@app.delete("/delete_ticket/{ticket_id}")
async def delete_ticket(ticket_id: int):
    try:
        print(f"Deleting ticket: {ticket_id}")
        return db.delete_ticket(ticket_id)
    except Exception as e:
        print(f"Error deleting ticket: {e}")
        raise HTTPException(status_code=404, detail=f"Ticket with ID {ticket_id} not found")

@app.get("/")
async def read_root():
    try:
        print("Reached root endpoint")
        return {"Hello": "World"}
    except Exception as e:
        return {"error": str(e)}
    

@app.get("/health_check")
async def health_check():
    try:
        # Perform health check logic here (e.g., database connection, external service check)
        return {"status": "healthy"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}