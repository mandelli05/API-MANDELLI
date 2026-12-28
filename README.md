# Task Management API

A professional REST API for managing tasks built with FastAPI, Python, and Docker.

## Features

- Full CRUD operations for tasks
- RESTful API design
- Automatic API documentation with Swagger UI
- Docker containerization
- Pydantic models for data validation
- SQLAlchemy ORM for database operations
- Dependency injection for database sessions

## Project Structure

```
app/
├── api/
│   └── v1/
│       ├── endpoints/
│       │   └── tasks.py
│       └── router.py
├── core/
│   └── config.py
├── crud/
│   └── task.py
├── db/
│   └── session.py
├── models/
│   └── task.py
└── schemas/
    └── task.py
tests/
└── test_tasks.py
```

## Requirements

- Python 3.11+
- Docker (optional, for containerization)

## Installation

### Local Development

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

### Using Docker

1. Build and run with Docker Compose:
   ```bash
   docker-compose up --build
   ```

2. Or build and run directly:
   ```bash
   docker build -t task-management-api .
   docker run -p 8000:8000 task-management-api
   ```

## API Documentation

Once the application is running, visit:
- Swagger UI: http://localhost:8000/api/v1/docs
- ReDoc: http://localhost:8000/api/v1/redoc

## API Endpoints

### Tasks

- `POST /api/v1/tasks/` - Create a new task
- `GET /api/v1/tasks/` - Retrieve all tasks (with pagination)
- `GET /api/v1/tasks/{task_id}` - Retrieve a specific task
- `PUT /api/v1/tasks/{task_id}` - Update a specific task
- `DELETE /api/v1/tasks/{task_id}` - Delete a specific task

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```
PROJECT_NAME=Task Management API
VERSION=1.0.0
DESCRIPTION=A professional REST API for managing tasks
API_V1_STR=/api/v1
HOST=0.0.0.0
PORT=8000
BACKEND_CORS_ORIGINS=["http://localhost:3000","http://localhost:8080"]
DATABASE_URL=sqlite:///./test.db
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=43200
ENABLE_SWAGGER_UI=True
```

## Running Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The tests use an in-memory SQLite database, so they never touch your data.

## License

MIT