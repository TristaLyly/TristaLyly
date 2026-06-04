"""Tests for src.utils.validators."""

import pytest

from src.utils.validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
)


# --- is_valid_email ---


class TestIsValidEmail:
    @pytest.mark.parametrize(
        "email",
        [
            "user@example.com",
            "first.last@domain.org",
            "user+tag@sub.domain.com",
            "user123@test.io",
        ],
    )
    def test_valid(self, email):
        assert is_valid_email(email) is True

    @pytest.mark.parametrize(
        "email",
        [
            "not-an-email",
            "@domain.com",
            "user@",
            "user@.com",
            "",
            "user @domain.com",
        ],
    )
    def test_invalid(self, email):
        assert is_valid_email(email) is False


# --- is_valid_url ---


class TestIsValidUrl:
    @pytest.mark.parametrize(
        "url",
        [
            "http://example.com",
            "https://www.example.com",
            "https://example.com/path/to/page",
            "http://example.com:8080",
            "https://sub.domain.example.org/path",
        ],
    )
    def test_valid(self, url):
        assert is_valid_url(url) is True

    @pytest.mark.parametrize(
        "url",
        [
            "ftp://example.com",
            "example.com",
            "http://",
            "",
            "not a url",
        ],
    )
    def test_invalid(self, url):
        assert is_valid_url(url) is False


# --- is_valid_ipv4 ---


class TestIsValidIpv4:
    @pytest.mark.parametrize(
        "ip",
        ["192.168.1.1", "0.0.0.0", "255.255.255.255", "10.0.0.1", "127.0.0.1"],
    )
    def test_valid(self, ip):
        assert is_valid_ipv4(ip) is True

    @pytest.mark.parametrize(
        "ip",
        ["256.1.1.1", "1.1.1", "1.1.1.1.1", "abc.def.ghi.jkl", "", "192.168.1.999"],
    )
    def test_invalid(self, ip):
        assert is_valid_ipv4(ip) is False


# --- is_strong_password ---


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("abcdefg1!") is False

    def test_no_lowercase(self):
        assert is_strong_password("ABCDEFG1!") is False

    def test_no_digit(self):
        assert is_strong_password("Abcdefgh!") is False

    def test_no_special(self):
        assert is_strong_password("Abcdefg1") is False

    def test_custom_min_length(self):
        assert is_strong_password("Ab1!", min_length=4) is True


# --- is_valid_hex_color ---


class TestIsValidHexColor:
    @pytest.mark.parametrize("color", ["#fff", "#FFF", "#000000", "#abcdef", "#ABC"])
    def test_valid(self, color):
        assert is_valid_hex_color(color) is True

    @pytest.mark.parametrize("color", ["fff", "#gggggg", "#12345", "#1234567", "", "#"])
    def test_invalid(self, color):
        assert is_valid_hex_color(color) is False


# --- is_valid_credit_card ---


class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_mastercard(self):
        assert is_valid_credit_card("5500-0000-0000-0004") is True

    def test_invalid_luhn(self):
        assert is_valid_credit_card("1234567890123456") is False

    def test_too_short(self):
        assert is_valid_credit_card("1234") is False

    def test_non_numeric(self):
        assert is_valid_credit_card("abcdefghijklm") is False

    def test_empty(self):
        assert is_valid_credit_card("") is False


# --- is_valid_phone ---


class TestIsValidPhone:
    @pytest.mark.parametrize(
        "phone",
        [
            "+12345678901",
            "1234567890",
            "+1 234 567 8901",
            "(123) 456-7890",
        ],
    )
    def test_valid(self, phone):
        assert is_valid_phone(phone) is True

    @pytest.mark.parametrize(
        "phone",
        [
            "123",
            "abcdefghij",
            "",
        ],
    )
    def test_invalid(self, phone):
        assert is_valid_phone(phone) is False
