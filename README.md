# Task Flow FastAPI Server

FastAPI server for Task Flow application with SQLAlchemy ORM.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file from `.env.example`:
```bash
cp .env.example .env
```

3. Update `.env` with your database connection string:
```
DATABASE_URL=postgresql://user:password@localhost:5432/taskflow
JWT_SECRET=your-secret-key-here
```

4. Run the server:
```bash
uvicorn main:app --reload
```

The server will start on `http://localhost:8000` by default.

## API Endpoints

### Authentication

- `POST /auth/signup` - Register a new user
  - Request body: `{ "email": "user@example.com", "password": "password123", "name": "User Name" }`
  - Returns: `{ "token": "...", "user": {...} }`

- `POST /auth/login` - Login user
  - Request body: `{ "email": "user@example.com", "password": "password123" }`
  - Returns: `{ "token": "...", "user": {...} }`

## Database

The server uses SQLAlchemy ORM with PostgreSQL. Tables are created automatically on first run.

## Development

- API documentation: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`
