import pytest


@pytest.fixture(scope="session")
def api_base_url() -> str:
    """Base URL of the Toolshop REST API."""
    return "https://api.practicesoftwaretesting.com"
