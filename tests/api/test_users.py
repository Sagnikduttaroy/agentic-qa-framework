import pytest
import httpx
from pydantic import ValidationError
from core.schemas import UserResponse


@pytest.mark.parametrize("user_id", [1, 2, 3])
async def test_get_user(api_client: httpx.AsyncClient, user_id: int):
    response = await api_client.get(f"/users/{user_id}")
    assert response.status_code == 200
    user = UserResponse.model_validate(response.json())
    assert user.id == user_id


def test_user_response_invalid_payload():
    malformed_payload = {
        "id": -1,
        "name": "Invalid User",
        "username": "invaliduser",
        # missing email and negative id
        "company": {
            "name": "Invalid Company",
            "catchPhrase": "Invalid catchphrase"
        }
    }
    with pytest.raises(ValidationError):
        UserResponse.model_validate(malformed_payload)
