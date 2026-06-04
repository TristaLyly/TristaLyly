"""Data-conversion utilities."""

from __future__ import annotations

import json
from typing import Any

__all__ = [
    "celsius_to_fahrenheit",
    "fahrenheit_to_celsius",
    "kg_to_lb",
    "lb_to_kg",
    "km_to_miles",
    "miles_to_km",
    "bytes_to_human",
    "flatten_dict",
    "deep_merge",
    "safe_json_loads",
]


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def kg_to_lb(kg: float) -> float:
    """Convert kilograms to pounds."""
    if kg < 0:
        raise ValueError("Weight must be non-negative")
    return kg * 2.20462


def lb_to_kg(lb: float) -> float:
    """Convert pounds to kilograms."""
    if lb < 0:
        raise ValueError("Weight must be non-negative")
    return lb / 2.20462


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles."""
    if km < 0:
        raise ValueError("Distance must be non-negative")
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometres."""
    if miles < 0:
        raise ValueError("Distance must be non-negative")
    return miles / 0.621371


def bytes_to_human(n: int) -> str:
    """Convert a byte count to a human-readable string (e.g. ``1.5 GB``)."""
    if n < 0:
        raise ValueError("Byte count must be non-negative")
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024:
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024  # type: ignore[assignment]
    return f"{n:.1f} PB"


def flatten_dict(
    d: dict[str, Any],
    parent_key: str = "",
    separator: str = ".",
) -> dict[str, Any]:
    """Flatten a nested dict, joining keys with ``separator``."""
    items: list[tuple[str, Any]] = []
    for k, v in d.items():
        new_key = f"{parent_key}{separator}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, separator).items())
        else:
            items.append((new_key, v))
    return dict(items)


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    """Recursively merge ``override`` into ``base`` (non-mutating)."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def safe_json_loads(text: str, default: Any = None) -> Any:
    """Parse JSON, returning ``default`` on failure."""
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return default
