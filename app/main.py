
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from decimal import Decimal

from app.database import get_connection
from app.fee_calculator import calculate_fee

app = FastAPI(title="Wiremit Transfer API")


class TransferRequest(BaseModel):
    customer_id: int
    recipient_id: int
    amount: Decimal


@app.get("/health")
def health_check():
    try:
        connection = get_connection()
        connection.execute("SELECT 1")
        connection.close()

        return {
            "status": "ok",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )


@app.post("/transfers", status_code=201)
def create_transfer(transfer: TransferRequest):

    if transfer.amount < 10 or transfer.amount > 1000:
        raise HTTPException(
            status_code=400,
            detail="Amount must be between $10 and $1000"
        )

    try:
        fee = calculate_fee(transfer.amount)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    connection = get_connection()

    customer = connection.execute(
        "SELECT id FROM customers WHERE id = ?",
        (transfer.customer_id,)
    ).fetchone()

    if not customer:
        connection.close()
        raise HTTPException(status_code=400, detail="Customer not found")

    recipient = connection.execute(
        """
        SELECT id FROM recipients
        WHERE id = ? AND customer_id = ?
        """,
        (transfer.recipient_id, transfer.customer_id)
    ).fetchone()

    if not recipient:
        connection.close()
        raise HTTPException(
            status_code=400,
            detail="Recipient does not belong to this customer"
        )

    total = transfer.amount + fee

    cursor = connection.execute(
        """
        INSERT INTO transfers
        (customer_id, recipient_id, amount, fee, total, status)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            transfer.customer_id,
            transfer.recipient_id,
            float(transfer.amount),
            float(fee),
            float(total),
            "PENDING"
        )
    )

    connection.commit()
    transfer_id = cursor.lastrowid
    connection.close()

    return {
        "id": transfer_id,
        "customer_id": transfer.customer_id,
        "recipient_id": transfer.recipient_id,
        "amount": str(transfer.amount),
        "fee": str(fee),
        "total": str(total),
        "status": "PENDING"
    }


@app.get("/transfers/{transfer_id}")
def get_transfer(transfer_id: int):

    connection = get_connection()

    transfer = connection.execute(
        "SELECT * FROM transfers WHERE id = ?",
        (transfer_id,)
    ).fetchone()

    connection.close()

    if not transfer:
        raise HTTPException(
            status_code=404,
            detail="Transfer not found"
        )

    return dict(transfer)


@app.patch("/transfers/{transfer_id}/cancel")
def cancel_transfer(transfer_id: int):

    connection = get_connection()

    transfer = connection.execute(
        "SELECT * FROM transfers WHERE id = ?",
        (transfer_id,)
    ).fetchone()

    if not transfer:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Transfer not found"
        )

    if transfer["status"] != "PENDING":
        connection.close()
        raise HTTPException(
            status_code=409,
            detail="Only pending transfers can be cancelled"
        )

    connection.execute(
        "UPDATE transfers SET status = 'CANCELLED' WHERE id = ?",
        (transfer_id,)
    )

    connection.commit()
    connection.close()

    return {
        "message": "Transfer cancelled successfully",
        "transfer_id": transfer_id,
        "status": "CANCELLED"
    }


@app.get("/customers/{customer_id}/transfers")
def get_customer_transfers(
    customer_id: int,
    status: str | None = None
):

    connection = get_connection()

    customer = connection.execute(
        "SELECT id FROM customers WHERE id = ?",
        (customer_id,)
    ).fetchone()

    if not customer:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    query = """
        SELECT * FROM transfers
        WHERE customer_id = ?
    """
    parameters = [customer_id]

    if status:
        status = status.upper()

        if status not in ["PENDING", "PAID", "FAILED", "CANCELLED"]:
            connection.close()
            raise HTTPException(
                status_code=400,
                detail="Invalid transfer status"
            )

        query += " AND status = ?"
        parameters.append(status)

    query += " ORDER BY datetime(created_at) DESC, id DESC"

    transfers = connection.execute(
        query,
        parameters
    ).fetchall()

    connection.close()

    return [dict(transfer) for transfer in transfers]
