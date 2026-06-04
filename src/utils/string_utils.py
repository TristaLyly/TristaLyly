"""String manipulation utilities."""

__all__ = [
    "slugify",
    "truncate",
    "camel_to_snake",
    "snake_to_camel",
    "word_count",
    "is_palindrome",
    "title_case",
    "strip_html_tags",
    "mask_string",
]


def slugify(text: str, separator: str = "-") -> str:
    """Convert a string to a URL-friendly slug.

    Lowercases, replaces spaces/special chars with ``separator``,
    and strips leading/trailing separators.
    """
    import re

    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", separator, text)
    text = text.strip(separator)
    return text


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate ``text`` to ``max_length`` characters, appending ``suffix``."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    if max_length <= len(suffix):
        return text[:max_length]
    return text[: max_length - len(suffix)] + suffix


def camel_to_snake(name: str) -> str:
    """Convert a camelCase or PascalCase string to snake_case."""
    import re

    s1 = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    return re.sub(r"([a-z\d])([A-Z])", r"\1_\2", s1).lower()


def snake_to_camel(name: str, pascal: bool = False) -> str:
    """Convert a snake_case string to camelCase (or PascalCase)."""
    parts = name.split("_")
    if pascal:
        return "".join(word.capitalize() for word in parts)
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def word_count(text: str) -> int:
    """Return the number of words in ``text``."""
    return len(text.split())


def is_palindrome(text: str) -> bool:
    """Check whether ``text`` is a palindrome (case-insensitive, ignoring spaces)."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def title_case(text: str) -> str:
    """Capitalise the first letter of each word, lowercase the rest."""
    return " ".join(word.capitalize() for word in text.split())


def strip_html_tags(html: str) -> str:
    """Remove HTML tags from a string."""
    import re

    return re.sub(r"<[^>]+>", "", html)


def mask_string(text: str, visible: int = 4, mask_char: str = "*") -> str:
    """Mask all but the last ``visible`` characters of ``text``."""
    if visible < 0:
        raise ValueError("visible must be non-negative")
    if len(text) <= visible:
        return text
    if visible == 0:
        return mask_char * len(text)
    return mask_char * (len(text) - visible) + text[-visible:]
