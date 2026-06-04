"""Input validation utilities."""

from __future__ import annotations

import re

__all__ = [
    "is_valid_email",
    "is_valid_url",
    "is_valid_ipv4",
    "is_strong_password",
    "is_valid_hex_color",
    "is_valid_credit_card",
    "is_valid_phone",
]

_EMAIL_RE = re.compile(
    r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
)

_URL_RE = re.compile(
    r"^https?://"
    r"([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}"
    r"(:\d+)?"
    r"(/[^\s]*)?$"
)

_IPV4_RE = re.compile(
    r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$"
)

_HEX_COLOR_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")

_PHONE_RE = re.compile(r"^\+?1?\d{9,15}$")


def is_valid_email(email: str) -> bool:
    """Return *True* if ``email`` looks like a valid e-mail address."""
    return bool(_EMAIL_RE.match(email))


def is_valid_url(url: str) -> bool:
    """Return *True* if ``url`` looks like a valid HTTP(S) URL."""
    return bool(_URL_RE.match(url))


def is_valid_ipv4(ip: str) -> bool:
    """Return *True* if ``ip`` is a valid IPv4 address."""
    m = _IPV4_RE.match(ip)
    if not m:
        return False
    return all(0 <= int(octet) <= 255 for octet in m.groups())


def is_strong_password(password: str, min_length: int = 8) -> bool:
    """Check that ``password`` meets strength requirements.

    Requirements: at least ``min_length`` chars, one uppercase letter,
    one lowercase letter, one digit, and one special character.
    """
    if len(password) < min_length:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_hex_color(color: str) -> bool:
    """Return *True* if ``color`` is a valid hex colour code (#RGB or #RRGGBB)."""
    return bool(_HEX_COLOR_RE.match(color))


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit-card number using the Luhn algorithm."""
    digits = number.replace(" ", "").replace("-", "")
    if not digits.isdigit() or len(digits) < 13 or len(digits) > 19:
        return False
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def is_valid_phone(phone: str) -> bool:
    """Return *True* if ``phone`` matches a basic international format."""
    cleaned = phone.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
    return bool(_PHONE_RE.match(cleaned))
