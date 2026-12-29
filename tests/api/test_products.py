import requests


def test_get_products_returns_at_least_one_product(api_base_url: str) -> None:
    response = requests.get(f"{api_base_url}/products", timeout=30)

    assert response.status_code == 200
    assert len(response.json()["data"]) > 0
