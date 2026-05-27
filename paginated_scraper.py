from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

BY_MAP = {
    "class_name": By.CLASS_NAME,
    "css_selector": By.CSS_SELECTOR,
    "id": By.ID,
    "name": By.NAME,
    "tag_name": By.TAG_NAME,
    "xpath": By.XPATH,
}


@dataclass(frozen=True)
class Locator:
    by: str
    value: str

    def resolve(self) -> tuple[str, str]:
        if self.by not in BY_MAP:
            raise ValueError(f"Unknown locator type: {self.by!r}")
        return BY_MAP[self.by], self.value


@dataclass(frozen=True)
class SiteConfig:
    name: str
    url: str
    item: Locator
    next: Locator | None = None

    @classmethod
    def from_dict(cls, name: str, data: dict[str, Any]) -> SiteConfig:
        item = data.get("item")
        if not item:
            raise ValueError(f"Site {name!r} is missing required 'item' locator")

        next_data = data.get("next")
        return cls(
            name=name,
            url=data["url"],
            item=Locator(**item),
            next=Locator(**next_data) if next_data else None,
        )


class PaginatedScraper:
    def __init__(self, driver: WebDriver | None = None):
        self._driver = driver
        self._owns_driver = driver is None

    def _driver_or_create(self) -> WebDriver:
        if self._driver is None:
            self._driver = webdriver.Chrome()
        return self._driver

    def scrape(self, site: SiteConfig) -> list[str]:
        driver = self._driver_or_create()
        driver.get(site.url)

        results: list[str] = []
        while True:
            results.extend(self._extract_text(driver, site.item))

            if site.next is None:
                break

            next_buttons = driver.find_elements(*site.next.resolve())
            if not next_buttons:
                break

            next_buttons[0].click()

        return results

    @staticmethod
    def _extract_text(driver: WebDriver, locator: Locator) -> list[str]:
        elements = driver.find_elements(*locator.resolve())
        return [element.text for element in elements if element.text]

    def close(self) -> None:
        if self._owns_driver and self._driver is not None:
            self._driver.quit()
            self._driver = None

    def __enter__(self) -> PaginatedScraper:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
