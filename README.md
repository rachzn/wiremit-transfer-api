
# Wiremit Transfer API

a money transfer API built with Python, FastAPI
 and SQLite.

I chose to focus mostly on the backend and data management. my goal is to build
a functional transfer service with clear API endpoints and a reliable database. I am really interested in backend 
and I believe a position in this specific area woukd be very benefical for me considering that even this assignment helped me strengthen my understanding of
how applications handle data and people's requests
I used python and fastAPI to develop the API, SQLite for the data storage and Pytest to test the fee calculation and functionalities.

Also, I included docker config and github actions workflow.

#decisions and assumptions to note

i used sqlite because it is lightweight and I already have experience using it.
each recipient is linked to a customer, ensuring that customers can only send transfers to their own registered recipients.
transfer amounts are restricted to a minimum of $10 and max of $1000
transfer fee is calculated as 3% of amount, min is $2
new transfers are saved with "Pending" status
only pending transfers can be cancelled
sample customers, recipients are included in the db schema for tests and demos only
the SQLite db is stored locally and can be placed in Docker volume for persistence.

tests were written using Pytest
The tests covers:

fee calculations
amounts outside permitted range
successful tranfer creation
requests for transfer that doesnt exist

In the future:

add authentication
introduce more comprehensive error handling
consider PostgreSQL for a larger production application.
add a frontend interface for customers to interact with the API

I included Docker but was not able to verify it locally

#what its doing

- Creating customer transfers.
- Calculating transfer fees at 3% of the amount, with a minimum fee of $2.
- Validatingvcustomer and recipient ownership.
- Retrievingvindividual transfers.
- Canceling pending transfers.
- Viewing customer transfer history.
- Filtering transfers by status.
- Check API and database health.


# Tech Stack

- Python 
- FastAPI
- SQLite
- Pydantic
- Pytest
- Docker
- GitHub 


# Setup

### 1. Clone the repository

```bash
git clone https://github.com/rachzn/wiremit-transfer-api.git
cd wiremit-transfer-api
```

### 2. Create a Venv

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate
```

### 3. Installing dependencies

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

The API is available at:

http://127.0.0.1:8000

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

## Docker

Docker and Docker Compose can be used to build and run the application:

```bash
docker compose up --build
```

