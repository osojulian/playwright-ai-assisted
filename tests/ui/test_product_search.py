import re

from playwright.sync_api import Page, expect

from pages.home_page import HomePage


def test_search_shows_only_matching_products(page: Page) -> None:
    search_term = "pliers"
    home_page = HomePage(page)
    home_page.open()

    home_page.search(search_term)

    expect(home_page.search_results).to_be_visible()
    # A failed search also ends as completed, but with no products
    expect(home_page.search_result_names.first).to_be_visible()
    for name in home_page.search_result_names.all_inner_texts():
        assert search_term in name.lower()
    expect(home_page.search_result_count).to_contain_text(
        re.compile(search_term, re.IGNORECASE)
    )
