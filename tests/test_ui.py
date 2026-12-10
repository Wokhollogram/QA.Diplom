import pytest
from playwright.sync_api import Page, expect
from pages import CatalogPage


@pytest.fixture()
def catalog(page: Page, config: dict) -> CatalogPage:
    return CatalogPage(page, config["base_url"])


def test_home(page: Page, catalog: CatalogPage) -> None:
    catalog.open_home()
    expect(page.locator("body")).to_contain_text("Open Library")


def test_search_hobbit(catalog: CatalogPage) -> None:
    catalog.find_books("The Hobbit")
    catalog.expect_title("The Hobbit")


def test_search_lord_of_the_rings(catalog: CatalogPage) -> None:
    catalog.find_books("The Lord of the Rings")
    catalog.expect_title("The Lord of the Rings")


def test_open_hobbit_work(catalog: CatalogPage) -> None:
    catalog.open_work("OL27482W")
    catalog.expect_title("The Hobbit")


def test_open_lotr_work(catalog: CatalogPage) -> None:
    catalog.open_work("OL27448W")
    catalog.expect_title("The Lord of the Rings")
