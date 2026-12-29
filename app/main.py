
from fastapi import FastAPI, HTTPException

from app.schemas import TicketCreate, TicketUpdate
from app.database import database_connection, create_table


app = FastAPI(title="Ticketing API")

create_table()


@app.get("/")
def home():
    return {"message": "Welcome to Ticketing API!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# CREATE ticket
@app.post("/tickets")
def create_ticket(ticket: TicketCreate):

    with database_connection() as connection:

        cursor = connection.execute(
            """
            INSERT INTO tickets
            (title, description, customer_name, priority)
            VALUES (?, ?, ?, ?)
            """,
            (
                ticket.title,
                ticket.description,
                ticket.customer_name,
                ticket.priority
            )
        )

        connection.commit()

        ticket_id = cursor.lastrowid

        saved_ticket = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,)
        ).fetchone()

        return dict(saved_ticket)


# GET all tickets
@app.get("/tickets")
def get_tickets():

    with database_connection() as connection:

        tickets = connection.execute(
            "SELECT * FROM tickets"
        ).fetchall()

        return [dict(ticket) for ticket in tickets]


# GET ticket by ID
@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):

    with database_connection() as connection:

        ticket = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,)
        ).fetchone()

        if ticket is None:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        return dict(ticket)


# UPDATE ticket
@app.put("/tickets/{ticket_id}")
def update_ticket(ticket_id: int, ticket: TicketUpdate):

    with database_connection() as connection:

        cursor = connection.execute(
            """
            UPDATE tickets
            SET title = ?, description = ?,
                customer_name = ?, priority = ?, status = ?
            WHERE id = ?
            """,
            (
                ticket.title,
                ticket.description,
                ticket.customer_name,
                ticket.priority,
                ticket.status,
                ticket_id
            )
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        connection.commit()

        updated_ticket = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,)
        ).fetchone()

        return dict(updated_ticket)


# DELETE ticket
@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int):

    with database_connection() as connection:

        cursor = connection.execute(
            "DELETE FROM tickets WHERE id = ?",
            (ticket_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        connection.commit()

        return {"message": "Ticket deleted successfully"}
