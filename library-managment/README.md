# Level 2 — Basic+

## Project 2: Library Management API

### Framework

Django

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
