# Python Framework Practice Projects — Core Python to Advanced

1. **FastAPI Project 1** — Task Manager API
2. **FastAPI Project 2** — Library Management API
3. **FastAPI Project 3** — Expense/Finance API
4. **FastAPI Project 4** — E-commerce Backend
5. **Django Project 1** — Blog/CMS
6. **Django Project 2** — Library/Inventory Management
7. **Django Project 3** — Employee/Leave Management
8. **Django + REST Framework Project** — Multi-role Business API
9. **Advanced FastAPI Project** — Order Processing / Booking System
10. **Capstone** — Production-style Healthcare/E-commerce Platform

---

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

---

# Level 2 — Basic+

## Project 2: Library Management API

### Framework

FastAPI

### Difficulty

Beginner → Intermediate

### Objective

Build a backend for a library.

This is especially useful because it introduces relationships between database tables and business rules.

### Entities

#### Author

- ID
- Name
- Biography

#### Category

- ID
- Name

#### Book

- ID
- Title
- ISBN
- Published date
- Author
- Category
- Total copies
- Available copies

#### Member

- ID
- Name
- Email
- Phone
- Membership date
- Active status

#### Borrow Transaction

- ID
- Book
- Member
- Borrow date
- Due date
- Return date
- Status

### Functional Requirements

#### Books

- Create book
- Update book
- Delete book
- Get book
- List books
- Search by title
- Search by author
- Filter by category
- Filter available books
- Pagination

Example:

```text
GET /books?page=1&page_size=10&title=python&author=James&category=Programming&available=true
```

#### Borrowing

A member can borrow a book only when:

```text
available_copies > 0
```

When borrowing:

```text
available_copies -= 1
```

When returning:

```text
available_copies += 1
```

#### Business Rules

- A member cannot borrow the same book twice while it is still borrowed
- A book cannot be borrowed when no copies are available
- Only active members can borrow
- Returning an already-returned book should fail
- Due date must be after borrow date

### Database Relationships

Practice:

- One-to-many
- Many-to-one
- Foreign keys
- Relationships
- Joins

### Authentication

Add:

- Member registration
- Login
- JWT authentication

Roles:

```text
LIBRARIAN
MEMBER
```

Librarian:

- Manage books
- Manage authors
- Manage categories
- Manage members

Member:

- Search books
- Borrow books
- Return books
- View borrowing history

### Framework Concepts to Learn

- JWT authentication
- Dependencies
- SQLAlchemy relationships
- Transactions
- Pagination
- Service layer
- Repository layer
- Configuration management

### Completion Criteria

You should be comfortable building a multi-table FastAPI application without copying a tutorial.

---

# Level 3 — Intermediate

## Project 3: Personal Expense Management API

### Framework

FastAPI

### Difficulty

Intermediate

### Objective

Build a personal finance API that records income and expenses and generates reports.

### Entities

#### User

- ID
- Name
- Email
- Password

#### Category

Examples:

```text
Food
Travel
Shopping
Rent
Salary
Investment
Entertainment
Utilities
```

#### Transaction

- ID
- User
- Category
- Amount
- Transaction type
- Date
- Description

Transaction types:

```text
INCOME
EXPENSE
```

### Functional Requirements

- Register
- Login
- JWT authentication
- Create category
- Create transaction
- Update transaction
- Delete transaction
- List transactions
- Search transactions
- Filter by category
- Filter by date range
- Filter by transaction type
- Pagination

### Reporting APIs

Implement:

```text
GET /reports/monthly
GET /reports/category-summary
GET /reports/yearly
GET /reports/cash-flow
```

Example response concept:

```text
January

Income      = 100000
Expense      = 65000
Savings      = 35000
```

### Advanced Query Requirements

Support:

```text
?from_date=2026-01-01
&to_date=2026-01-31
&category=Food
&type=EXPENSE
```

### Framework Concepts to Learn

- Advanced Pydantic validation
- Dependency injection
- Authentication dependencies
- Database transactions
- Aggregation queries
- Background tasks
- Configuration
- Logging
- Testing

### Testing

Write tests for:

- Registration
- Login
- Authentication
- Transaction creation
- Invalid transaction
- Report calculation
- Unauthorized access

---

# Level 4 — Intermediate+

## Project 4: E-Commerce Backend

### Framework

FastAPI

### Difficulty

Intermediate → Advanced

### Objective

Build a simplified backend similar to the backend concepts used by an e-commerce application.

Do not try to build Amazon/Flipkart-level functionality.

Build a realistic small e-commerce backend.

### Entities

```text
User
Address
Category
Product
ProductImage
Inventory
Cart
CartItem
Order
OrderItem
Payment
Coupon
Review
```

### Product Requirements

Product:

- ID
- Name
- Description
- SKU
- Price
- Discount
- Category
- Stock
- Active status

Support:

- Product creation
- Product update
- Product deletion
- Product search
- Category filtering
- Price filtering
- Pagination
- Sorting

### Cart

A user can:

- Add product
- Remove product
- Increase quantity
- Decrease quantity
- View cart
- Clear cart

Business rule:

```text
requested_quantity <= available_stock
```

### Order

Order flow:

```text
Cart
 ↓
Checkout
 ↓
Validate inventory
 ↓
Calculate total
 ↓
Apply coupon
 ↓
Create order
 ↓
Reduce inventory
 ↓
Create payment
```

### Order Status

```text
PENDING
CONFIRMED
PROCESSING
SHIPPED
DELIVERED
CANCELLED
```

### Payment Status

```text
PENDING
SUCCESS
FAILED
REFUNDED
```

Initially create a fake payment service.

Do not integrate a real payment gateway in the first version.

### Authentication

Roles:

```text
ADMIN
CUSTOMER
```

Admin:

- Manage products
- Manage categories
- Manage inventory
- View orders

Customer:

- Browse products
- Manage cart
- Place orders
- View orders
- Review products

### Important Business Rules

- Cannot order an inactive product
- Cannot order more than available inventory
- Cannot cancel a delivered order
- Cannot review a product that was never purchased
- Coupon cannot be expired
- Coupon usage limits must be respected

### Framework Concepts

Learn:

- Middleware
- Authentication
- Authorization
- Dependency injection
- Database transactions
- Background tasks
- Caching
- Logging
- Exception handling
- API versioning
- OpenAPI documentation

---

# Level 5 — Django Basic

## Project 5: Blog / Content Management System

### Framework

Django

### Difficulty

Beginner

### Objective

Learn Django by building a server-rendered application instead of another REST API.

### Entities

```text
User
Category
Post
Comment
Tag
```

### Post

- Title
- Slug
- Content
- Author
- Category
- Published date
- Updated date
- Status

Status:

```text
DRAFT
PUBLISHED
```

### Functional Requirements

Public users:

- View posts
- Search posts
- Filter by category
- View post details
- Add comments

Authenticated users:

- Create post
- Edit post
- Delete post
- Publish post

Admin:

- Manage users
- Manage posts
- Manage categories
- Moderate comments

### Django Concepts to Learn

Only learn:

- Project/app structure
- Models
- Migrations
- Admin
- URLs
- Views
- Templates
- Forms
- Static files
- Authentication
- Django ORM

### Important Goal

Do not use Django REST Framework for this project.

Learn Django itself first.

---

# Level 6 — Django Intermediate

## Project 6: Library / Inventory Management System

### Framework

Django + Django REST Framework

### Difficulty

Intermediate

### Objective

Rebuild your earlier Library Management API using Django.

This is important because you will be able to compare:

```text
FastAPI + SQLAlchemy
```

with:

```text
Django + Django ORM + DRF
```

### Modules

```text
Authentication
Books
Authors
Categories
Members
Borrowing
Reports
```

### Requirements

Implement:

- JWT authentication
- Role-based permissions
- CRUD APIs
- Search
- Filtering
- Ordering
- Pagination
- Validation
- Database relationships
- Reports

### DRF Concepts to Learn

- Serializer
- ModelSerializer
- APIView
- GenericAPIView
- ViewSet
- Router
- Permission
- Authentication
- Pagination
- Filtering
- Throttling

### Comparison Exercise

Implement the same API in both frameworks:

```text
GET /books
POST /books
GET /books/{id}
PUT /books/{id}
DELETE /books/{id}
```

Then compare:

```text
FastAPI
vs
Django REST Framework
```

Compare:

- Code size
- Validation
- Authentication
- ORM
- Routing
- Testing
- Documentation
- Performance
- Developer experience

---

# Level 7 — Django Intermediate+

## Project 7: Employee Leave Management System

### Framework

Django + Django REST Framework

### Difficulty

Intermediate → Advanced

### Objective

Build a realistic business application.

### Roles

```text
EMPLOYEE
MANAGER
HR
ADMIN
```

### Entities

```text
Employee
Department
Manager
LeaveType
LeaveBalance
LeaveRequest
Holiday
Attendance
```

### Leave Types

```text
CASUAL
SICK
ANNUAL
UNPAID
```

### Leave Request Flow

```text
Employee
   ↓
Submit Leave
   ↓
Manager Review
   ↓
Approved / Rejected
   ↓
Update Leave Balance
```

### Business Rules

- Employee cannot request leave for past dates
- Employee cannot request more days than available balance
- Employee cannot have overlapping approved leave
- Manager cannot approve their own leave
- HR can override manager decisions
- Leave balance should update only after approval

### Features

- Employee registration
- Employee profile
- Department management
- Leave balance
- Leave request
- Approval workflow
- Rejection workflow
- Holiday calendar
- Leave history
- Reports

### Advanced Requirements

Add:

- Email notification
- Background task
- Audit log
- API rate limiting
- Search/filtering
- Automated tests

---

# Level 8 — Advanced FastAPI

## Project 8: Appointment / Booking Management Platform

### Framework

FastAPI

### Difficulty

Advanced

### Objective

Build a booking system where users can book time slots with service providers.

You can use this as a generic platform for:

- Doctor appointments
- Salon appointments
- Consultant appointments
- Training sessions
- Service bookings

### Entities

```text
User
Provider
Service
Availability
TimeSlot
Booking
Payment
Notification
```

### Booking Flow

```text
User
 ↓
Search Provider
 ↓
Select Service
 ↓
View Available Slots
 ↓
Select Slot
 ↓
Create Booking
 ↓
Payment
 ↓
Booking Confirmation
 ↓
Notification
```

### Important Challenge

Prevent double booking.

Example:

Two users request:

```text
10:00 AM - 10:30 AM
```

at almost the same time.

Only one request should succeed.

### Requirements

Implement:

- Provider registration
- Provider availability
- Service creation
- Slot generation
- Search
- Booking
- Cancellation
- Rescheduling
- Payment simulation
- Notifications

### Advanced Backend Concepts

Learn:

- Database transactions
- Row locking
- Race conditions
- Idempotency
- Redis
- Background workers
- Celery
- Caching
- Rate limiting
- Structured logging

---

# Level 9 — Advanced

## Project 9: Food Delivery Backend

### Framework

Django + DRF or FastAPI

### Difficulty

Advanced

### Objective

Build a backend representing a simplified food delivery platform.

### Actors

```text
CUSTOMER
RESTAURANT
DELIVERY_PARTNER
ADMIN
```

### Entities

```text
User
Restaurant
RestaurantBranch
Menu
MenuItem
Cart
Order
OrderItem
Payment
DeliveryPartner
Delivery
Coupon
Review
Notification
```

### Customer Features

- Register/login
- Find restaurants
- Search menu
- Add items to cart
- Place order
- Apply coupon
- Pay
- Track order
- Cancel order
- Review restaurant

### Restaurant Features

- Manage restaurant
- Manage menu
- Accept/reject order
- Update order status

### Delivery Partner Features

- Accept delivery
- Update delivery status
- View assigned deliveries

### Order Flow

```text
PLACED
 ↓
RESTAURANT_ACCEPTED
 ↓
PREPARING
 ↓
READY_FOR_PICKUP
 ↓
PICKED_UP
 ↓
OUT_FOR_DELIVERY
 ↓
DELIVERED
```

### Advanced Requirements

- Inventory validation
- Order transaction
- Payment transaction
- Idempotent order creation
- Background notifications
- Redis caching
- Celery worker
- Retry failed tasks
- Audit logs

---

# Level 10 — Capstone

## Project 10: Production-Style Healthcare Platform

### Framework

FastAPI or Django + DRF

### Difficulty

Advanced / Portfolio Project

### Objective

Build a production-style backend that combines almost everything you learned.

The domain can be changed to:

- Healthcare
- E-commerce
- Insurance
- Logistics
- Banking
- Education

Healthcare is a good choice because it provides many realistic business workflows.

### Modules

```text
Authentication
User Management
Patient
Doctor
Hospital
Appointment
Prescription
Medical Record
Notification
Payment
Reports
Audit
```

### Authentication

Support:

```text
ADMIN
DOCTOR
PATIENT
STAFF
```

Requirements:

- Login
- Logout
- JWT access token
- Refresh token
- Password reset
- Role-based authorization

### Patient

- Profile
- Medical history
- Appointments
- Prescriptions
- Reports

### Doctor

- Profile
- Specialization
- Availability
- Appointments
- Patient records
- Prescriptions

### Appointment

Flow:

```text
Patient
 ↓
Search Doctor
 ↓
View Availability
 ↓
Select Slot
 ↓
Book Appointment
 ↓
Payment
 ↓
Confirmation
```

### Medical Record

A medical record should contain:

- Patient
- Doctor
- Diagnosis
- Notes
- Prescription
- Date
- Attachments

### Notification

Support:

```text
Email
In-app notification
```

Use background processing for notifications.

### Reporting

Create reports such as:

```text
Appointments per day
Appointments per doctor
Revenue per month
Patients per month
Cancelled appointments
Most requested specialties
```

### Production Requirements

Add:

- PostgreSQL
- Redis
- Celery
- Docker
- Environment-based configuration
- Logging
- Error handling
- API versioning
- Health check
- Metrics
- Unit tests
- Integration tests
- Authentication tests
- Database transaction tests
- CI pipeline

---

# Project Progression

| Project | Framework | Level | Main Learning |
|---|---|---|---|
| Task Manager | FastAPI | Basic | REST + CRUD |
| Library API | FastAPI | Basic+ | Relationships + JWT |
| Expense API | FastAPI | Intermediate | Queries + reports |
| E-commerce | FastAPI | Intermediate+ | Business logic |
| Blog CMS | Django | Basic | Django fundamentals |
| Library API | Django + DRF | Intermediate | DRF |
| Leave Management | Django + DRF | Intermediate+ | Workflow |
| Booking Platform | FastAPI | Advanced | Transactions + concurrency |
| Food Delivery | Django/FastAPI | Advanced | Distributed backend concepts |
| Healthcare Platform | Django/FastAPI | Capstone | Production architecture |

---

# How You Should Learn Each Project

Do **not** study the entire framework first.

Use this cycle.

## Step 1 — Define the requirements

Read the project requirements and identify:

```text
Entities
Relationships
APIs
Business rules
Authentication
Database
```

## Step 2 — Design the database

Before writing framework code, draw:

```text
User
  |
  +---- Task
```

For larger projects, create an ER diagram.

## Step 3 — Identify the framework concepts you need

For example, Project 1 requires:

```text
FastAPI
Pydantic
SQLAlchemy
Dependency Injection
JWT
Testing
```

Study only those concepts.

## Step 4 — Build without a tutorial

Use documentation when you get stuck.

Do not copy an entire YouTube project.

## Step 5 — Test manually

Use:

```text
Swagger
Postman
curl
```

## Step 6 — Write automated tests

Start with:

```text
Happy path
Validation error
Authentication error
Business rule error
Not found
```

## Step 7 — Refactor

After the first version works, restructure the application.

Example:

```text
app/
├── main.py
├── config.py
├── database.py
├── models/
├── schemas/
├── routers/
├── services/
├── repositories/
├── dependencies/
├── exceptions/
└── tests/
```

Do not create all these folders on Day 1. Introduce them when the project becomes large enough to need them.

---

# Recommended Learning Strategy for You

Since you recently learned Core Python, I would **not** start with the Healthcare or E-commerce project.

Use this progression:

```text
Core Python
    ↓
FastAPI Task Manager
    ↓
FastAPI Library Management
    ↓
FastAPI Expense Management
    ↓
FastAPI E-commerce
    ↓
Django Blog
    ↓
Django + DRF Library
    ↓
Django Leave Management
    ↓
Advanced Booking System
    ↓
Production Capstone
```

The most important milestone is:

> **After Project 2, you should be able to create a small FastAPI backend from a set of requirements without following a tutorial.**

After Project 4, you should have enough practical FastAPI experience to start learning advanced backend architecture.

After the Django projects, you should understand the practical difference between Django and FastAPI rather than just knowing their syntax.

---

# Optional Project Extensions

Once a project is working, add features one at a time.

## Extension 1 — Authentication

```text
JWT
Refresh Token
Role-based access
Password hashing
```

## Extension 2 — Database

Move:

```text
SQLite → PostgreSQL
```

## Extension 3 — Performance

Add:

```text
Redis
Caching
Database indexes
Pagination
Query optimization
```

## Extension 4 — Background Processing

Add:

```text
Celery
Redis/RabbitMQ
Scheduled jobs
Retry mechanism
```

## Extension 5 — Observability

Add:

```text
Logging
Request ID
Error tracking
Metrics
Health checks
OpenTelemetry
```

## Extension 6 — Deployment

Containerize with:

```text
Docker
Docker Compose
PostgreSQL
Redis
Application server
Nginx
```

## Extension 7 — CI/CD

Add:

```text
Automated tests
Linting
Formatting
Build
Docker image
Deployment
```

---

# Final Recommendation

For your current stage, focus on **FastAPI first**.

Do not try to learn:

```text
FastAPI
Django
DRF
Celery
Redis
Docker
Kubernetes
```

all at once.

Start with:

```text
Project 1
    ↓
FastAPI + Pydantic + SQLAlchemy
    ↓
Project 2
    ↓
JWT + Relationships + Business Logic
    ↓
Project 3
    ↓
Testing + Reporting + Advanced Queries
    ↓
Project 4
    ↓
Real-world E-commerce Architecture
```

Then move to Django.

The goal is not:

> "I know FastAPI."

The goal is:

> "Give me a backend requirement and I can design the database, APIs, business logic, validation, authentication, tests, and project structure myself."
