from playwright.sync_api import Page


class HomePage:
    """Toolshop home page, which lists the products."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_names = page.locator('[data-test="product-name"]')
        self.search_input = page.locator('[data-test="search-query"]')
        self.search_button = page.locator('[data-test="search-submit"]')
        # The page sets this value only when the new results are shown
        self.search_results = page.locator('[data-test="search_completed"]')
        self.search_result_names = self.search_results.locator(self.product_names)
        self.no_results_message = self.search_results.locator(
            '[data-test="no-results"]'
        )
        # Visible before the search finishes: wait for search_results first
        self.search_result_count = page.locator('[data-test="search-result-count"]')

    def open(self) -> None:
        self.page.goto("/")

    def search(self, text: str) -> None:
        self.search_input.fill(text)
        self.search_button.click()
