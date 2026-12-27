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


def test_search_without_matches_shows_no_products(page: Page) -> None:
    home_page = HomePage(page)
    home_page.open()

    with page.expect_response("**/products/search**") as response_info:
        home_page.search("xyz123")

    # If the API fails, the page also shows the "no products" message
    assert response_info.value.ok
    expect(home_page.search_results).to_be_visible()
    expect(home_page.no_results_message).to_have_text("There are no products found.")
    expect(home_page.no_results_message).to_be_visible()
    expect(home_page.product_names).to_have_count(0)
