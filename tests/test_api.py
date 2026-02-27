import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# Valid values API testing
def test_api_hello_valid(client):
    response = client.post(
        "api/hello",
        json={
            "first_name": "Alice",
            "name": "Dupont"
        }
    )
    assert response.status_code == 200
    assert "message" in response.get_json()
    assert response.get_json()["message"] == "Hello Alice Dupont"

# Missing fields API testing
def test_api_hello_missing_field(client):
    response = client.post(
        "api/hello",
        json={
            "first_name": "Alice"
        }
    )
    assert response.status_code == 400
    assert "error" in response.get_json()

# Invalid type API testing
@pytest.mark.parametrize("invalid_value", [123, [], {}, 4.5])
def test_api_invalid_type_first_name(client, invalid_value):
    response = client.post(
        "/api/hello",
        json={
            "first_name": invalid_value,
            "name": "Dupont"
        }
    )

    assert response.status_code == 400
    assert "error" in response.get_json()


@pytest.mark.parametrize("invalid_value", [123, [], {}, 4.5])
def test_api_invalid_type_first_name(client, invalid_value):
    response = client.post(
        "/api/hello",
        json={
            "first_name": invalid_value,
            "name": "Dupont"
        }
    )

    assert response.status_code == 400
    assert "error" in response.get_json()