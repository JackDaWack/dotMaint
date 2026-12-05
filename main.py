from fastapi import FastAPI, HTTPException
from models import MaintenanceTicket, Priority, Status
import database as db
import ticket_service

app = FastAPI()
app.include_router(ticket_service.router)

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