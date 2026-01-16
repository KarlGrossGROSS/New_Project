from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal
from datetime import datetime
import json
from pathlib import Path


app = FastAPI()

tickets: list["Ticket"] = []


class Ticket(BaseModel):
    id: str
    title: str
    description: str
    status: Literal["open", "in_progress", "closed"]
    created_at: datetime


class TicketCreation(BaseModel):
    title: str
    description: str


class TicketStatusUpdate(BaseModel):
    status: Literal["open", "in_progress", "closed"]

def save_tickets_to_file():
    file_path = Path("tickets.json")

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "id": ticket.id,
                    "title": ticket.title,
                    "description": ticket.description,
                    "status": ticket.status,
                    "created_at": ticket.created_at.isoformat(),
                }
                for ticket in tickets
            ],
            f,
            indent=2,
        )


@app.post("/tickets", response_model=Ticket, status_code=201)
def create_ticket(data: TicketCreation):
    if tickets:
        max_id = max(int(ticket.id) for ticket in tickets)
        next_id = str(max_id + 1)
    else:
        next_id = "1"
    ticket = Ticket(
        id=next_id,
        title=data.title,
        description=data.description,
        status="open",
        created_at=datetime.utcnow(),
    )
    tickets.append(ticket)
    save_tickets_to_file()
    return ticket



@app.get("/tickets", response_model=list[Ticket])
def list_tickets():
    return tickets


@app.patch("/tickets/{ticket_id}", response_model=Ticket)
def update_ticket_status(ticket_id: str, update: TicketStatusUpdate):
    for ticket in tickets:
        if ticket.id == ticket_id:
            ticket.status = update.status
            return ticket
    raise HTTPException(status_code=404, detail="Ticket not found")


@app.on_event("startup")
def load_tickets():
    file_path = Path("tickets.json")

    if not file_path.exists():
        return

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    for raw_ticket in data:
        ticket = Ticket(
            id=raw_ticket["id"],
            title=raw_ticket["title"],
            description=raw_ticket["description"],
            status=raw_ticket["status"],
            created_at=datetime.fromisoformat(
                raw_ticket["created_at"].replace("Z", "+00:00")
            ),
        )
        tickets.append(ticket)
