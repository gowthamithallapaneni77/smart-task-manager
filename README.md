# Smart Task Manager

## 1. Overview

Smart Task Manager is a small full-stack task management system built to demonstrate clean architecture, validation, and change resilience.

### Stack

- Backend: Python + Flask (REST API)
- Database: SQLite (Relational Database)
- ORM: SQLAlchemy
- Frontend: React
- HTTP Client: Axios

The system supports CRUD operations while emphasizing structure, correctness, and safe interfaces rather than feature volume.

---

## 2. Architecture

The system follows a layered client-server architecture:

React (Client)
        ↓
Flask REST API
        ↓
SQLite Database

### Separation of Concerns

- `models.py` → Data layer (database schema & ORM models)
- `routes.py` → API layer (request handling & validation)
- `app.py` → Application configuration & bootstrapping
- React frontend → Presentation & state management

This separation ensures modularity and improves maintainability.

---

## 3. Design Decisions

### Why Flask?
Flask provides explicit control over routing and validation while keeping the system lightweight and easy to reason about.

### Why SQLite?
SQLite is a relational database suitable for small systems and local development, reducing infrastructure complexity.

### Why SQLAlchemy?
It enforces schema definition and provides abstraction over SQL, reducing accidental data misuse.

### Why Separate Files?
Decoupling application layers improves clarity and minimizes cross-layer coupling, increasing change resilience.

---

## 4. Correctness & Interface Safety

The system actively prevents invalid states:

- Task title cannot be empty
- Status values are restricted to: `Pending`, `Completed`
- Empty request bodies are rejected
- Proper HTTP status codes are returned (200, 201, 400, 404)
- Errors are returned in structured JSON format

This ensures predictable API behavior and guards against misuse.

---

## 5. Change Resilience

The modular structure allows features to evolve independently.

For example:
- Adding authentication would not require rewriting model logic.
- Adding filtering or pagination would affect only the API layer.
- The frontend communicates only through defined REST endpoints.

This reduces ripple effects when extending functionality.

---

## 6. Observability

- Explicit JSON error responses
- Clear HTTP status codes
- Structured API responses
- Flask debug mode enabled for development diagnostics

Failures are visible and diagnosable.

---

## 7. AI Usage

AI tools were used under controlled constraints to:

- Scaffold initial structure
- Suggest validation improvements
- Refine documentation

All generated code was manually reviewed and tested before integration.  
Architecture decisions and validation logic were human-directed.

No proprietary or external code was reused.

---

## 8. Tradeoffs & Limitations

- No authentication layer
- Minimal UI styling
- No automated test suite (future enhancement)
- SQLite used for simplicity instead of production-grade DB

The goal was to prioritize clarity and structural correctness over feature volume.

---

## 9. Future Improvements

- Authentication & authorization
- Task filtering & pagination
- Status toggle from UI
- Automated test coverage
- Deployment configuration

---

## 10. How to Run

### Backend

bash:
cd backend
venv\Scripts\activate
python app.py


Runs at:
http://127.0.0.1:5000


### Frontend
bash:
cd frontend
npm start

Runs at:
http://localhost:3000


---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|------------|
| GET | /tasks | Fetch all tasks |
| POST | /tasks | Create task |
| PUT | /tasks/<id> | Update task |
| DELETE | /tasks/<id> | Delete task |

---
## 7. Verification & Testing

Basic automated tests were implemented using `pytest` to validate core API behavior.

The test suite verifies:

- Task creation returns correct HTTP status (201)
- Empty title validation returns 400
- Fetching tasks returns expected data structure
- Database state is isolated during testing using an in-memory SQLite database

Tests are executed using:
cd backend
pytest


This ensures that validation logic and core API behavior remain correct as the system evolves.




-------------



This project prioritizes simplicity, structural clarity, and safe interfaces over feature complexity.