from playwright.sync_api import Page, expect

from pages.home_page import HomePage


def test_home_page_shows_products(page: Page) -> None:
    home_page = HomePage(page)

    home_page.open()

    expect(home_page.product_names.first).to_be_visible()
