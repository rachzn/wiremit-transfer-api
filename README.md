
# Wiremit Transfer API

A simple money transfer API built with Python, FastAPI and SQLite.

## Features

- Create customer transfers.
- Calculate transfer fees at 3% of the amount, with a minimum fee of $2.
- Validate customer and recipient ownership.
- Retrieve individual transfers.
- Cancel pending transfers.
- View customer transfer history.
- Filter transfers by status.
- Check API and database health.

## Technology Stack

- Python 3
- FastAPI
- SQLite
- Pydantic
- Pytest
- Docker
- GitHub Actions

## Project Structure

```text
wiremit-transfer-api/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── fee_calculator.py
│   └── main.py
├── tests/
│   ├── test_fee_calculator.py
│   └── test_api.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── schema.sql
├── queries.sql
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .dockerignore
└── README.md
```

## Local Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd wiremit-transfer-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialise the database

```bash
python -c "from app.database import initialize_database; initialize_database()"
```

### 5. Start the API

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check API and database |
| POST | /transfers | Create a transfer |
| GET | /transfers/{id} | Retrieve a transfer |
| PATCH | /transfers/{id}/cancel | Cancel a pending transfer |
| GET | /customers/{id}/transfers | View customer transfers |

The customer transfer endpoint accepts an optional `status` query parameter.

Example:

```text
GET /customers/1/transfers?status=PENDING
```

## Transfer Fee Calculation

The transfer fee is 3% of the transfer amount, subject to a minimum fee of $2.

```text
fee = max(amount * 0.03, 2.00)
total = amount + fee
```

Valid transfer amounts range from $10 to $1,000.

## Running Tests

Run all automated tests with:

```bash
python -m pytest -v
```

The tests cover fee calculations, invalid amounts, transfer creation, cancellation and missing transfers.

## SQL Queries

The `queries.sql` file contains queries for:

1. Pending transfers older than one hour.
2. Monthly transfer amounts and fees per customer.
3. Customers who have never sent a transfer.

## Docker

Docker and Docker Compose can be used to build and run the application:

```bash
docker compose up --build
```

The SQLite database is stored in a persistent Docker volume.

## Continuous Integration

GitHub Actions runs the automated test suite when changes are pushed to the main branch or when a pull request is created.

## Future Improvements

- Add authentication and authorisation.
- Introduce structured logging and better error handling.
- Add pagination to transfer history.
- Use database migrations.
- Add integration tests and deployment configuration.
