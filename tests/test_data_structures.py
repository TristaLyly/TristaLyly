"""Tests for src.utils.data_structures."""

import pytest

from src.utils.data_structures import (
    Queue,
    Stack,
    chunk,
    group_by,
    invert_dict,
    unique,
)


# --- Stack ---


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push("a")
        assert s.peek() == "a"
        assert s.size() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2

    def test_pop_empty_raises(self):
        with pytest.raises(IndexError, match="empty stack"):
            Stack().pop()

    def test_peek_empty_raises(self):
        with pytest.raises(IndexError, match="empty stack"):
            Stack().peek()

    def test_repr(self):
        s = Stack()
        s.push(1)
        assert repr(s) == "Stack([1])"


# --- Queue ---


class TestQueue:
    def test_enqueue_dequeue(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"

    def test_peek(self):
        q = Queue()
        q.enqueue(1)
        assert q.peek() == 1
        assert q.size() == 1

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.size() == 3

    def test_dequeue_empty_raises(self):
        with pytest.raises(IndexError, match="empty queue"):
            Queue().dequeue()

    def test_peek_empty_raises(self):
        with pytest.raises(IndexError, match="empty queue"):
            Queue().peek()

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        assert repr(q) == "Queue([1])"


# --- chunk ---


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_single_element_chunks(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_iterable(self):
        assert chunk([], 3) == []

    def test_size_zero_raises(self):
        with pytest.raises(ValueError, match="size must be positive"):
            chunk([1, 2], 0)

    def test_negative_size_raises(self):
        with pytest.raises(ValueError, match="size must be positive"):
            chunk([1, 2], -1)


# --- unique ---


class TestUnique:
    def test_basic(self):
        assert unique([1, 2, 3, 2, 1]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_all_duplicates(self):
        assert unique([1, 1, 1]) == [1]

    def test_empty(self):
        assert unique([]) == []

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_strings(self):
        assert unique(["a", "b", "a", "c"]) == ["a", "b", "c"]


# --- group_by ---


class TestGroupBy:
    def test_basic(self):
        items = [
            {"name": "Alice", "dept": "eng"},
            {"name": "Bob", "dept": "eng"},
            {"name": "Carol", "dept": "sales"},
        ]
        result = group_by(items, "dept")
        assert len(result["eng"]) == 2
        assert len(result["sales"]) == 1

    def test_single_group(self):
        items = [{"x": 1}, {"x": 1}]
        result = group_by(items, "x")
        assert result == {1: [{"x": 1}, {"x": 1}]}

    def test_empty(self):
        assert group_by([], "key") == {}


# --- invert_dict ---


class TestInvertDict:
    def test_basic(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}

    def test_duplicate_values_raises(self):
        with pytest.raises(ValueError, match="Duplicate value"):
            invert_dict({"a": 1, "b": 1})
