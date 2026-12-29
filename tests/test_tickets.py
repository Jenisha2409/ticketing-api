
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app import database


# Temporary database for every test
@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test.db"

    monkeypatch.setattr(database, "DATABASE_NAME", str(test_db))

    database.create_table()

    with TestClient(app) as test_client:
        yield test_client


# Sample ticket data
def sample_ticket():
    return {
        "title": "Payment failed",
        "description": "Money deducted but order not placed",
        "customer_name": "Jenny",
        "priority": "High"
    }


# 1. Test home endpoint
def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Ticketing API!"
    }


# 2. Test health endpoint
def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


# 3. Test create ticket
def test_create_ticket(client):
    response = client.post("/tickets", json=sample_ticket())

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Payment failed"
    assert data["priority"] == "High"
    assert data["status"] == "Open"


# 4. Test get all tickets
def test_get_tickets(client):
    client.post("/tickets", json=sample_ticket())

    response = client.get("/tickets")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Payment failed"


# 5. Test get ticket by ID
def test_get_ticket(client):
    create_response = client.post("/tickets", json=sample_ticket())
    ticket_id = create_response.json()["id"]

    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 200
    assert response.json()["id"] == ticket_id


# 6. Test get nonexistent ticket
def test_get_ticket_not_found(client):
    response = client.get("/tickets/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Ticket not found"


# 7. Test update ticket
def test_update_ticket(client):
    create_response = client.post("/tickets", json=sample_ticket())
    ticket_id = create_response.json()["id"]

    updated_data = {
        "title": "Payment issue resolved",
        "description": "Refund successfully processed",
        "customer_name": "Jenny",
        "priority": "Medium",
        "status": "Closed"
    }

    response = client.put(
        f"/tickets/{ticket_id}",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Payment issue resolved"
    assert response.json()["priority"] == "Medium"
    assert response.json()["status"] == "Closed"


# 8. Test update nonexistent ticket
def test_update_ticket_not_found(client):
    updated_data = {
        "title": "Updated ticket",
        "description": "Updated description",
        "customer_name": "Jenny",
        "priority": "High",
        "status": "Closed"
    }

    response = client.put("/tickets/999", json=updated_data)

    assert response.status_code == 404


# 9. Test delete ticket
def test_delete_ticket(client):
    create_response = client.post("/tickets", json=sample_ticket())
    ticket_id = create_response.json()["id"]

    response = client.delete(f"/tickets/{ticket_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Ticket deleted successfully"

    # Confirm ticket no longer exists
    get_response = client.get(f"/tickets/{ticket_id}")

    assert get_response.status_code == 404


# 10. Test delete nonexistent ticket
def test_delete_ticket_not_found(client):
    response = client.delete("/tickets/999")

    assert response.status_code == 404


# 11. Test invalid create request
def test_create_ticket_invalid_data(client):
    invalid_data = {
        "description": "Missing title",
        "customer_name": "Jenny",
        "priority": "High"
    }

    response = client.post("/tickets", json=invalid_data)

    assert response.status_code == 422



def test_create_ticket_invalid_priority(client):
    invalid_data = sample_ticket()
    invalid_data["priority"] = "Super Urgent"

    response = client.post("/tickets", json=invalid_data)

    assert response.status_code == 422


def test_create_ticket_short_title(client):
    invalid_data = sample_ticket()
    invalid_data["title"] = "Hi"

    response = client.post("/tickets", json=invalid_data)

    assert response.status_code == 422
