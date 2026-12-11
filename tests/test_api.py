
import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app import main


@pytest.fixture
def client(tmp_path, monkeypatch):
    database_path = tmp_path / "test.db"

    connection = sqlite3.connect(database_path)
    schema_path = Path(__file__).resolve().parent.parent / "schema.sql"

    with open(schema_path, "r") as file:
        connection.executescript(file.read())

    connection.close()

    def test_connection():
        conn = sqlite3.connect(database_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    monkeypatch.setattr(main, "get_connection", test_connection)

    return TestClient(main.app)


def test_create_transfer(client):
    response = client.post(
        "/transfers",
        json={
            "customer_id": 1,
            "recipient_id": 1,
            "amount": 100
        }
    )

    assert response.status_code == 201
    assert response.json()["fee"] == "3.00"
    assert response.json()["total"] == "103.00"
    assert response.json()["status"] == "PENDING"


def test_invalid_transfer_amount(client):
    response = client.post(
        "/transfers",
        json={
            "customer_id": 1,
            "recipient_id": 1,
            "amount": 5
        }
    )

    assert response.status_code == 400


def test_cancel_transfer(client):
    created = client.post(
        "/transfers",
        json={
            "customer_id": 1,
            "recipient_id": 1,
            "amount": 100
        }
    )

    transfer_id = created.json()["id"]

    response = client.patch(
        f"/transfers/{transfer_id}/cancel"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "CANCELLED"


def test_transfer_not_found(client):
    response = client.get("/transfers/9999")

    assert response.status_code == 404
