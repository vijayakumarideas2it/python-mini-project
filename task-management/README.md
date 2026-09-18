# Level 1 — Basic

## Project 1: Task Management REST API

### Framework

FastAPI

### Difficulty

Beginner

### Objective

Build a REST API where users can create, read, update, delete, and filter tasks.

This project should be your first framework project because it connects Core Python concepts with HTTP APIs, validation, database operations, and CRUD.

### Functional Requirements

#### User

- Create a user
- Get user by ID
- List users
- Update user
- Delete user
- User email must be unique

#### Task

A task should contain:

- ID
- Title
- Description
- Status
- Priority
- Due date
- Created date
- Updated date
- Owner/user ID

Allowed status:

- TODO
- IN_PROGRESS
- COMPLETED

Allowed priority:

- LOW
- MEDIUM
- HIGH

#### Task Operations

- Create task
- Get task by ID
- List tasks
- Update task
- Delete task
- Mark task as completed
- Filter tasks by status
- Filter tasks by priority
- Search tasks by title
- Filter tasks by due date
- Pagination

### API Requirements

Implement endpoints similar to:

```text
POST   /users
GET    /users
GET    /users/{id}
PUT    /users/{id}
DELETE /users/{id}

POST   /tasks
GET    /tasks
GET    /tasks/{id}
PUT    /tasks/{id}
DELETE /tasks/{id}

PATCH  /tasks/{id}/complete
```

### Validation Requirements

- Title cannot be empty
- Email must be valid
- Priority must be valid
- Status must be valid
- Due date cannot contain invalid date data
- Return appropriate HTTP status codes
- Return meaningful error messages

### Database

Use:

- SQLite initially
- SQLAlchemy
- ORM models
- Database migrations

### Framework Concepts to Learn

Only learn these FastAPI concepts:

- Application creation
- Routing
- Path parameters
- Query parameters
- Request body
- Pydantic models
- Response models
- Dependency injection
- HTTP status codes
- Exception handling
- Database integration

### Core Python Practice

Use:

- Classes
- Enums
- Type hints
- Functions
- List/dictionary operations
- Exception handling
- Modules/packages

### Completion Criteria

You should be able to:

- Build the API without following a tutorial line-by-line
- Explain request → validation → service → database flow
- Test APIs using Swagger/OpenAPI
- Write basic unit tests
