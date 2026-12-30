import pytest

from fastapi.testclient import TestClient

import sys
from pathlib import Path

sys.path.append(str(Path("Phase13_Production_Deployment/FastAPI/7_TestClient").resolve()))
from main import app

from dependencies import get_expense_store


@pytest.fixture
def client():

    test_expenses = [
        {
            "id": 1,
            "description": "Office supplies",
            "amount": 550,
            "category": "Office"
        }
    ]

    def override_expense_store():
        return test_expenses

    app.dependency_overrides[
        get_expense_store
    ] = override_expense_store

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.clear()


def test_get_expenses(client):

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_expense_by_id(client):

    response = client.get("/expenses/1")

    assert response.status_code == 200

    assert response.json()["description"] == "Office supplies"


def test_expense_not_found(client):

    response = client.get("/expenses/999")

    assert response.status_code == 404


def test_create_expense(client):

    response = client.post(
        "/expenses",
        json={
            "description": "Internet bill",
            "amount": 1200,
            "category": "Utilities"
        }
    )

    assert response.status_code == 201

    assert response.json()["id"] == 2
    assert response.json()["amount"] == 1200


def test_invalid_expense(client):

    response = client.post(
        "/expenses",
        json={
            "description": "Office supplies",
            "amount": -500,
            "category": "Office"
        }
    )

    assert response.status_code == 422


def test_missing_field_expense(client):

    response = client.post(
        "/expenses",
        json={
            "amount": 500,
            "category": "Office"
        }
    )

    assert response.status_code == 422 
    errors = response.json()["detail"]

    assert any(
        error["loc"] == ["body", "description"]
        and error["type"] == "missing"
        for error in errors
    )

@pytest.fixture
def client2():

    test_expenses = []

    def override_expense_store():
        return test_expenses

    app.dependency_overrides[
        get_expense_store
    ] = override_expense_store

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.clear()

def test_empty_expense(client2):

    response = client2.get("/expenses")

    assert response.status_code == 200
    assert response.json() == []