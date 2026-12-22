# Bank Loan Application Management System

## 1. Project Overview

The Bank Loan Application Management System is a REST API application developed using FastAPI and PostgreSQL.

It allows users to register customers, create and manage loan applications, retrieve customer information, and track loan application statuses.

The project follows a modular structure with separate routers, database models, and Pydantic schemas.

## 2. Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Pydantic
- Uvicorn
- Psycopg
- Python-dotenv

## 3. Project Structure

```text
bank_loan_application/
│
├── migrations/
│   └── versions/
│
├── routers/
│   ├── __init__.py
│   ├── applications.py
│   └── customers.py
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── alembic.ini
├── test_db.py
├── test_models.py
├── test_orm_crud.py
├── test_schemas.py
├── README.md
└── .gitignore
```

## 4. Installation and Setup

### Clone the repository

```bash
git clone <repository-url>
cd bank_loan_application
```

### Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## 5. PostgreSQL Configuration

Create a PostgreSQL database for the project.

Create a `.env` file in the project root directory with the following variables:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=bank_loan_db
DB_USER=your_username
DB_PASSWORD=your_password
```

Replace the example credentials with your actual PostgreSQL configuration.

**Important:** Never commit your `.env` file to Git.

## 6. Database Migrations

Initialize or update the database schema using Alembic.

To generate a migration:

```bash
alembic revision --autogenerate -m "migration description"
```

To apply migrations:

```bash
alembic upgrade head
```

## 7. Run the Application

Start the FastAPI development server:

```bash
uvicorn main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc documentation:

```text
http://127.0.0.1:8000/redoc
```

## 8. API Endpoints

### Customer APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/customers/` | Register a new customer |
| GET | `/customers/` | Retrieve all customers with application counts |
| GET | `/customers/{customer_id}` | Retrieve customer by ID |

### Loan Application APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/applications/` | Create a loan application for an existing customer |
| GET | `/applications/` | Retrieve all loan applications |
| GET | `/applications/search` | Search applications by status |
| GET | `/applications/{application_id}` | Retrieve application by ID |
| PUT | `/applications/{application_id}` | Completely update an application |
| PATCH | `/applications/{application_id}` | Partially update an application |
| DELETE | `/applications/{application_id}` | Delete an application |

### Loan Application Statuses

- Pending
- Approved
- Rejected

## 9. Testing

Run the individual testing scripts:

```bash
python test_db.py
python test_models.py
python test_orm_crud.py
python test_schemas.py
```

## 10. Current Project Progress

- Module 1: Python Refresher and FastAPI Introduction
- Module 2: Git Workflow and Project Setup
- Module 3: Routing, Path Operations and Error Handling
- Module 4: Database Integration with PostgreSQL, SQLAlchemy and Alembic
- Module 5: CRUD APIs and Database Operations

## 11. Future Enhancements

- Authentication and authorization
- Loan eligibility calculations
- Loan approval workflow
- Pagination and sorting
- Automated API testing
- Logging and monitoring

---

**Project:** Bank Loan Application Management System
**Backend Framework:** FastAPI
**Database:** PostgreSQL
