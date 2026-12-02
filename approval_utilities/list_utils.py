from collections.abc import Callable, Iterable
from typing import Any


def format_list(
    alist: Iterable[Any], formatter: Callable[[Any], str] | None, header: str
) -> str:
    if formatter is None:
        formatter = FormatLineItem().print_item
    text = (header + "\n\n") if header else ""
    for i in alist:
        text += formatter(i) + "\n"
    return text


class FormatLineItem:
    def __init__(self) -> None:
        self.index = 0

    def print_item(self, item: Any) -> str:
        text = str(self.index) + ") " + str(item)
        self.index += 1
        return text
