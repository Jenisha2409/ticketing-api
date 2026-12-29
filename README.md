# 🎫 Ticketing API

A RESTful Ticket Management API built using **Python, FastAPI, SQLite, and Pydantic**.

This project allows users to create, retrieve, update, and delete support tickets through REST API endpoints.

## 🚀 Features

- Create support tickets
- Retrieve all tickets
- Retrieve individual tickets by ID
- Update existing tickets
- Delete tickets
- Input validation using Pydantic
- SQLite database integration
- HTTP error handling
- Automated API testing using Pytest
- Environment-based configuration

## 🛠️ Tech Stack

- Python
- FastAPI
- SQLite
- Pydantic
- Pytest
- HTTPX
- python-dotenv

## 📁 Project Structure

```text
ticketing-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── models.py
│   └── database.py
│
├── tests/
│   └── test_tickets.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Jenisha2409/ticketing-api.git
cd ticketing-api
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_NAME=tickets.db
```

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/tickets` | Create a ticket |
| GET | `/tickets` | Retrieve all tickets |
| GET | `/tickets/{ticket_id}` | Retrieve a ticket |
| PUT | `/tickets/{ticket_id}` | Update a ticket |
| DELETE | `/tickets/{ticket_id}` | Delete a ticket |

## 🧪 Run Automated Tests

```bash
python -m pytest -v
```

## 📌 Example: Create a Ticket

**POST** `/tickets`

```json
{
  "title": "Payment failed",
  "description": "Money deducted but order not placed",
  "customer_name": "Jenny",
  "priority": "High"
}
```

## 🔒 Security and Configuration

- Environment variables are stored locally in `.env`.
- Sensitive configuration files are excluded through `.gitignore`.
- Database files and virtual environments are not committed to Git.

## 👩‍💻 Author

**Jenisha Sojitra**

GitHub: [Jenisha2409](https://github.com/Jenisha2409)

---

Built as a hands-on backend development project using FastAPI and Python. ❤️