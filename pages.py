from playwright.sync_api import Page, expect


class CatalogPage:
    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url

    def open_home(self) -> None:
        self.page.goto(self.base_url + "/", wait_until="domcontentloaded")

    def find_books(self, title: str) -> None:
        self.page.goto(self.base_url + "/search?q=" + title.replace(" ", "+"),
                       wait_until="domcontentloaded")

    def open_work(self, work_id: str) -> None:
        self.page.goto(self.base_url + "/works/" + work_id,
                       wait_until="domcontentloaded")

    def expect_title(self, title: str) -> None:
        expect(self.page.locator("body")).to_contain_text(title, ignore_case=True)
