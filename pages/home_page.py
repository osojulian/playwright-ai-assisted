from playwright.sync_api import Page


class HomePage:
    """Toolshop home page, which lists the products."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_names = page.locator('[data-test="product-name"]')

    def open(self) -> None:
        self.page.goto("/")
