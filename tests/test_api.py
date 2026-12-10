import os
from typing import Any

import pytest
import requests


def fetch(config: dict[str, Any], path: str,
          params: dict[str, str] | None = None) -> requests.Response:
    email = os.getenv("QA_CONTACT_EMAIL", "").strip()
    agent = f"OpenLibraryQA-Learning/1.0 ({email})" if email else "OpenLibraryQA-Learning/1.0"
    return requests.get(config["base_url"] + path, params=params,
                        headers={"Accept": "application/json", "User-Agent": agent},
                        timeout=config["http_timeout"])


def test_search_title(config: dict[str, Any]) -> None:
    response = fetch(config, "/search.json", {"title": "the hobbit", "limit": "1"})
    assert response.status_code == 200
    assert response.json()["docs"]


def test_search_authors(config: dict[str, Any]) -> None:
    response = fetch(config, "/search/authors.json", {"q": "tolkien", "limit": "1"})
    assert response.status_code == 200
    assert response.json()["docs"]


def test_get_work(config: dict[str, Any]) -> None:
    response = fetch(config, "/works/OL27448W.json")
    assert response.status_code == 200
    assert response.json()["key"] == "/works/OL27448W"


@pytest.mark.parametrize("path", ["/works/OL999999999999W.json",
                                  "/authors/OL999999999999A.json"])
def test_unknown_entity(config: dict[str, Any], path: str) -> None:
    response = fetch(config, path)
    assert response.status_code == 404, "Ожидание 404 следует подтвердить в Postman"
