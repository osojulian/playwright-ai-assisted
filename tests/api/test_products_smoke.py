import requests


def test_get_products_returns_200(api_base_url: str) -> None:
    response = requests.get(f"{api_base_url}/products", timeout=30)

    assert response.status_code == 200
