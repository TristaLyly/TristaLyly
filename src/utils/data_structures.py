"""Simple data-structure helpers."""

from __future__ import annotations

from typing import Any, Hashable, Iterable, TypeVar

__all__ = [
    "Stack",
    "Queue",
    "chunk",
    "unique",
    "group_by",
    "invert_dict",
]

T = TypeVar("T")


class Stack:
    """A simple LIFO stack."""

    def __init__(self) -> None:
        self._items: list[Any] = []

    def push(self, item: Any) -> None:
        self._items.append(item)

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return f"Stack({self._items!r})"


class Queue:
    """A simple FIFO queue."""

    def __init__(self) -> None:
        self._items: list[Any] = []

    def enqueue(self, item: Any) -> None:
        self._items.append(item)

    def dequeue(self) -> Any:
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.pop(0)

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("peek at empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return f"Queue({self._items!r})"


def chunk(iterable: Iterable[T], size: int) -> list[list[T]]:
    """Split ``iterable`` into chunks of ``size``."""
    if size <= 0:
        raise ValueError("size must be positive")
    items = list(iterable)
    return [items[i : i + size] for i in range(0, len(items), size)]


def unique(iterable: Iterable[Hashable]) -> list[Hashable]:
    """Return unique elements in order of first appearance."""
    seen: set[Hashable] = set()
    result: list[Hashable] = []
    for item in iterable:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(iterable: Iterable[Any], key: str) -> dict[Any, list[Any]]:
    """Group dicts by the value of ``key``."""
    groups: dict[Any, list[Any]] = {}
    for item in iterable:
        k = item[key]
        groups.setdefault(k, []).append(item)
    return groups


def invert_dict(d: dict[Hashable, Hashable]) -> dict[Hashable, Hashable]:
    """Swap keys and values.  Raises on duplicate values."""
    inverted: dict[Hashable, Hashable] = {}
    for k, v in d.items():
        if v in inverted:
            raise ValueError(f"Duplicate value: {v!r}")
        inverted[v] = k
    return inverted
