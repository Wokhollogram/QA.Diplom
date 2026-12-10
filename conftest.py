import json
import os
from pathlib import Path
from collections.abc import Iterator
from typing import Any

import pytest
from playwright.sync_api import Browser, Page, sync_playwright


@pytest.fixture(scope="session")
def config() -> dict[str, Any]:
    return json.loads((Path(__file__).parent / "config.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="session")
def browser(config: dict[str, Any]) -> Iterator[Browser]:
    with sync_playwright() as playwright:
        headless = os.getenv("HEADLESS", str(config["headless"])).lower() != "false"
        instance = playwright.chromium.launch(headless=headless)
        yield instance
        instance.close()


@pytest.fixture()
def page(browser: Browser, config: dict[str, Any]) -> Iterator[Page]:
    context = browser.new_context()
    context.set_default_timeout(config["timeout_ms"])
    tab = context.new_page()
    yield tab
    context.close()
