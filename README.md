# Education Progress API

A lightweight backend system for tracking user progress in educational content. Built with FastAPI and SQLite.

## Features

- Create users
- Track progress per user per lesson
- Retrieve all progress data with user information

## Tech Stack

- FastAPI
- SQLAlchemy (async)
- SQLite with aiosqlite
- Python 3.13+

## Project Structure

```
edu01/
├── app/
│   ├── main.py           # FastAPI app entry point
│   ├── database.py       # Database configuration
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py       # User model
│   │   └── progress.py   # Progress model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py       # User schemas
│   │   └── progress.py   # Progress schemas
│   └── routes/
│       ├── __init__.py
│       ├── users.py      # User endpoints
│       └── progress.py   # Progress endpoints
├── venv/                 # Virtual environment
├── database.db           # SQLite database
└── requirements.txt
```

## Setup and Installation

1. Clone the repository
```bash
git clone <repository-url>
cd edu01
```

2. Activate virtual environment
```bash
source venv/bin/activate
```

3. Install dependencies
```bash
pip install fastapi sqlalchemy aiosqlite uvicorn
```

4. Run the server
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

## API Endpoints

### 1. Create User

**POST** `/users`

Request body:
```json
{
  "name": "Amina",
  "email": "amina@example.com"
}
```

Response:
```json
{
  "id": 1,
  "name": "Amina",
  "email": "amina@example.com",
  "created_at": "2025-10-27T12:00:00",
  "updated_at": "2025-10-27T12:00:00"
}
```

### 2. Save Progress

**POST** `/progress`

Request body:
```json
{
  "user_id": 1,
  "lesson": "Math 1",
  "score": 90,
  "completed": true,
  "time_spent": 3600
}
```

Response:
```json
{
  "id": 1,
  "user_id": 1,
  "lesson": "Math 1",
  "score": 90,
  "completed": true,
  "time_spent": 3600,
  "created_at": "2025-10-27T12:00:00",
  "updated_at": "2025-10-27T12:00:00",
  "user": {
    "id": 1,
    "name": "Amina",
    "email": "amina@example.com",
    "created_at": "2025-10-27T12:00:00",
    "updated_at": "2025-10-27T12:00:00"
  }
}
```

### 3. Get All Progress

**GET** `/progress`

Response:
```json
[
  {
    "id": 1,
    "user_id": 1,
    "lesson": "Math 1",
    "score": 90,
    "completed": true,
    "time_spent": 3600,
    "created_at": "2025-10-27T12:00:00",
    "updated_at": "2025-10-27T12:00:00",
    "user": {
      "id": 1,
      "name": "Amina",
      "email": "amina@example.com",
      "created_at": "2025-10-27T12:00:00",
      "updated_at": "2025-10-27T12:00:00"
    }
  }
]
```

## Interactive API Documentation

Once the server is running, visit:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Testing with curl

Create a user:
```bash
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Amina"}'
```

Save progress:
```bash
curl -X POST http://127.0.0.1:8000/progress \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "lesson": "Math 1", "score": 90}'
```

Get all progress:
```bash
curl http://127.0.0.1:8000/progress
```

## Database Schema

### Users Table
- id (Primary Key)
- name
- email (optional, unique)
- created_at
- updated_at

### Progress Table
- id (Primary Key)
- user_id (Foreign Key)
- lesson
- score
- completed (default: false)
- time_spent (optional, in seconds)
- created_at
- updated_at
