# Finance Dashboard Backend

A backend API for a finance dashboard that supports multiple user roles, financial record management, and summary analytics. Built as part of a backend engineering assessment.

---

## What this project does

Different users interact with financial data based on their role. An admin can manage users and records, an analyst can view and create records and access dashboard insights, and a viewer can only see their own data. The goal was to build something clean, well structured, and easy to reason about.

---

## Stack

- Python 3.12
- FastAPI
- SQLAlchemy with MySQL
- JWT authentication via python-jose
- Password hashing via passlib and bcrypt
- Pydantic v2 for validation

---

## Getting started

**1. Create and activate a virtual environment**
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

**2. Install dependencies**
```bash
pip install fastapi uvicorn sqlalchemy pymysql python-jose passlib bcrypt==4.0.1 python-dotenv pydantic-settings email-validator python-multipart
```

**3. Create the database**
```sql
CREATE DATABASE finance_db;
```

**4. Set up your .env file in the project root**

DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/finance_db
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

**5. Run the server**
```bash
uvicorn main:app --reload
```

**6. Open the docs**

http://127.0.0.1:8000/docs

---

## Project structure

app/
├── api/
│   ├── dependencies.py         # get_current_user and require_role guards
│   └── routes/
│       ├── auth.py             # login
│       ├── user.py             # user management
│       ├── transaction.py      # financial records
│       └── dashboard.py        # analytics
├── core/
│   ├── config.py               # reads from .env
│   └── security.py             # hashing and JWT
├── db/
│   └── database.py             # engine, session, Base
├── models/
│   ├── user.py
│   └── transaction.py
├── schemas/
│   ├── user.py
│   └── transaction.py
└── services/
├── user_service.py
├── transaction_service.py
└── dashboard_service.py
main.py

---
## Roles and what they can do

**Viewer**
- Can log in and view their own transactions only
- Cannot access dashboard or create any records

**Analyst**
- Can create and update transactions
- Can view all transactions across users
- Can access all dashboard endpoints

**Admin**
- Full access to everything
- Can manage users — create, update, deactivate, delete
- Only role that can delete transactions
---

## Endpoints

### Auth
| Method | Endpoint | Access |
|---|---|---|
| POST | `/auth/login` | Public |

### Users
| Method | Endpoint | Access |
|---|---|---|
| POST | `/users/register` | Public |
| GET | `/users/me` | Any logged in user |
| GET | `/users/` | Admin |
| GET | `/users/{id}` | Admin |
| PUT | `/users/{id}` | Admin |
| DELETE | `/users/{id}` | Admin |

### Transactions
| Method | Endpoint | Access |
|---|---|---|
| POST | `/transactions/` | Analyst, Admin |
| GET | `/transactions/` | All roles |
| GET | `/transactions/{id}` | All roles |
| PUT | `/transactions/{id}` | Analyst, Admin |
| DELETE | `/transactions/{id}` | Admin |

### Dashboard
| Method | Endpoint | Description |
|---|---|---|
| GET | `/dashboard/summary` | Total income, expenses, net balance |
| GET | `/dashboard/by-category` | Totals grouped by category |
| GET | `/dashboard/recent` | Last 5 transactions |
| GET | `/dashboard/trends` | Monthly breakdown by type |

---

## Filtering transactions

The `GET /transactions/` endpoint accepts these optional query params:

- `type` — income or expense
- `category` — e.g. Salary, Rent
- `start_date` — format YYYY-MM-DD
- `end_date` — format YYYY-MM-DD

Example:
GET /transactions/?type=expense&start_date=2026-01-01&end_date=2026-04-30

---

## Notes and decisions

- Roles are set at registration for simplicity. In a real system, only admins would assign roles.
- Viewers only see their own transactions. Analysts and admins see everything.
- Only admins can delete transactions to avoid accidental data loss.
- Soft delete was skipped to keep things simple — hard delete is used instead.
- bcrypt is pinned to 4.0.1 because passlib 1.7.4 is not compatible with newer bcrypt versions.
- Tables are created automatically on server startup using SQLAlchemy's create_all.

## Repository

https://github.com/Maver1ck-10/finance-backend

## API Documentation

Run the server locally and visit:

http://127.0.0.1:8000/docs

This opens the full interactive Swagger UI where every endpoint can be tested directly.

