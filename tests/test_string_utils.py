"""Tests for src.utils.string_utils."""

import pytest

from src.utils.string_utils import (
    camel_to_snake,
    is_palindrome,
    mask_string,
    slugify,
    snake_to_camel,
    strip_html_tags,
    title_case,
    truncate,
    word_count,
)


# --- slugify ---


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_characters(self):
        assert slugify("Hello, World! @#$%") == "hello-world"

    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"

    def test_leading_trailing_spaces(self):
        assert slugify("  Hello World  ") == "hello-world"

    def test_empty_string(self):
        assert slugify("") == ""

    def test_multiple_spaces(self):
        assert slugify("Hello   World") == "hello-world"

    def test_unicode_preserved(self):
        assert slugify("café latte") == "café-latte"


# --- truncate ---


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("Hi", 10) == "Hi"

    def test_truncation_with_suffix(self):
        assert truncate("Hello World", 8) == "Hello..."

    def test_exact_length(self):
        assert truncate("Hello", 5) == "Hello"

    def test_custom_suffix(self):
        assert truncate("Hello World", 8, suffix="…") == "Hello W…"

    def test_max_length_zero(self):
        assert truncate("Hello", 0) == ""

    def test_max_length_less_than_suffix(self):
        assert truncate("Hello World", 2) == "He"

    def test_negative_max_length_raises(self):
        with pytest.raises(ValueError, match="max_length must be non-negative"):
            truncate("Hello", -1)


# --- camel_to_snake ---


class TestCamelToSnake:
    def test_camel_case(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal_case(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_acronym(self):
        assert camel_to_snake("HTTPSConnection") == "https_connection"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_already_snake(self):
        assert camel_to_snake("already_snake") == "already_snake"


# --- snake_to_camel ---


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_pascal(self):
        assert snake_to_camel("hello_world", pascal=True) == "HelloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_single_word_pascal(self):
        assert snake_to_camel("hello", pascal=True) == "Hello"


# --- word_count ---


class TestWordCount:
    def test_basic(self):
        assert word_count("Hello World") == 2

    def test_empty(self):
        assert word_count("") == 0

    def test_single_word(self):
        assert word_count("Hello") == 1

    def test_multiple_spaces(self):
        assert word_count("Hello   World   Foo") == 3


# --- is_palindrome ---


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar") is True

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True


# --- title_case ---


class TestTitleCase:
    def test_basic(self):
        assert title_case("hello world") == "Hello World"

    def test_already_title(self):
        assert title_case("Hello World") == "Hello World"

    def test_all_caps(self):
        assert title_case("HELLO WORLD") == "Hello World"

    def test_single_word(self):
        assert title_case("hello") == "Hello"


# --- strip_html_tags ---


class TestStripHtmlTags:
    def test_basic(self):
        assert strip_html_tags("<p>Hello</p>") == "Hello"

    def test_nested_tags(self):
        assert strip_html_tags("<div><p>Hello</p></div>") == "Hello"

    def test_no_tags(self):
        assert strip_html_tags("Hello World") == "Hello World"

    def test_self_closing(self):
        assert strip_html_tags("Hello<br/>World") == "HelloWorld"

    def test_attributes(self):
        assert strip_html_tags('<a href="url">Link</a>') == "Link"


# --- mask_string ---


class TestMaskString:
    def test_basic(self):
        assert mask_string("1234567890") == "******7890"

    def test_custom_visible(self):
        assert mask_string("1234567890", visible=2) == "********90"

    def test_custom_mask_char(self):
        assert mask_string("1234567890", mask_char="X") == "XXXXXX7890"

    def test_short_string(self):
        assert mask_string("12", visible=4) == "12"

    def test_visible_zero(self):
        assert mask_string("1234", visible=0) == "****"

    def test_negative_visible_raises(self):
        with pytest.raises(ValueError, match="visible must be non-negative"):
            mask_string("hello", visible=-1)
