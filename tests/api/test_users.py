import requests


def test_get_users_without_authentication_returns_401(api_base_url: str) -> None:
    response = requests.get(f"{api_base_url}/users", timeout=30)

    assert response.status_code == 401
    assert response.json() == {"message": "Unauthorized"}
