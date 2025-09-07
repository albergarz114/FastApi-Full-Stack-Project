from fastapi.testclient import TestClient
import random, string #for unique = True
from main import app
client = TestClient(app)

from sqlalchemy.orm import declarative_base
Base = declarative_base()


def test_get_transaction(client):

    response = client.get("/transactions/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)



def test_create_transaction(client):

    response = client.post("/transactions/", json={"amount": 505.89, "category":"Learning C++", "description":"It is hard", "is_income": True, "date": "2025-12-25"})
    assert response.status_code == 200
    data = response.json()

    assert data["amount"] == 505.89
    assert data["category"] == "Learning C++"
    assert data["description"] == "It is hard"
    assert data["is_income"] == True
    assert data["date"] == "2025-12-25"
    assert isinstance(data["id"], int)


def test_update_transaction(client):

    response = client.post("/transactions/", json={"amount": 505.89, "category":"Learning C++", "description":"It is hard", "is_income": True, "date": "2025-12-25"})
    assert response.status_code == 200
    transaction_id = response.json()["id"]

    update_response = client.put(f"/transactions/{transaction_id}", json={"amount": 50000.89, "category":"Learning Swift", "description":"It is moderate", "is_income": True, "date": "2021-12-22"})
    assert update_response.status_code == 200
    data = update_response.json()
    assert data == {"message":"Item updated successfully"}


def test_delete_transaction(client):

    response = client.post("/transactions/", json={"amount": 505.89, "category":"Learning C++", "description":"It is hard", "is_income": True, "date": "2025-12-25"})
    assert response.status_code == 200
    transaction_id = response.json()["id"]

    delete_response = client.delete(f"/transactions/{transaction_id}")
    assert delete_response.status_code == 200
    data = delete_response.json()
    assert data == {"message":"Item deleted successfully"}


