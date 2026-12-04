# === Stage 14: Постраничный вывод ===
# Project: BoardGameShelf
from typing import List, Optional, Tuple


class Page:
    def __init__(self, items: List, page_number: int, page_size: int, total: int):
        self.items = items
        self.page_number = page_number
        self.page_size = page_size
        self.total = total

    @property
    def total_pages(self) -> int:
        if self.page_size <= 0:
            return 0
        return (self.total + self.page_size - 1) // self.page_size


def paginate(items: List, page_number: int, page_size: int) -> Page:
    if page_size <= 0:
        page_size = 1
    if page_number <= 0:
        page_number = 1
    total = len(items)
    total_pages = (total + page_size - 1) // page_size
    if page_number > total_pages:
        page_number = 1
    start = (page_number - 1) * page_size
    end = start + page_size
    return Page(items[start:end], page_number, page_size, total)


def build_page_links(page: Page, base_url: str) -> dict:
    links = {}
    if page.page_number > 1:
        links["prev"] = f"{base_url}?page={page.page_number - 1}"
    if page.page_number < page.total_pages:
        links["next"] = f"{base_url}?page={page.page_number + 1}"
    return links


def normalize_page_params(page_number: Optional[int], page_size: Optional[int], default_size: int = 10) -> Tuple[int, int]:
    if page_size is None or page_size <= 0:
        page_size = default_size
    if page_number is None or page_number <= 0:
        page_number = 1
    return page_number, page_size


def get_game_page(games: List, page_number: Optional[int], page_size: Optional[int], default_size: int = 10) -> Page:
    number, size = normalize_page_params(page_number, page_size, default_size)
    return paginate(games, number, size)
