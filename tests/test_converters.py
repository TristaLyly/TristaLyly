"""Tests for src.utils.converters."""

import math

import pytest

from src.utils.converters import (
    bytes_to_human,
    celsius_to_fahrenheit,
    deep_merge,
    fahrenheit_to_celsius,
    flatten_dict,
    kg_to_lb,
    km_to_miles,
    lb_to_kg,
    miles_to_km,
    safe_json_loads,
)


# --- celsius_to_fahrenheit / fahrenheit_to_celsius ---


class TestTemperature:
    def test_freezing_c_to_f(self):
        assert celsius_to_fahrenheit(0) == 32

    def test_boiling_c_to_f(self):
        assert celsius_to_fahrenheit(100) == 212

    def test_freezing_f_to_c(self):
        assert fahrenheit_to_celsius(32) == 0

    def test_boiling_f_to_c(self):
        assert math.isclose(fahrenheit_to_celsius(212), 100, abs_tol=1e-9)

    def test_round_trip(self):
        assert math.isclose(fahrenheit_to_celsius(celsius_to_fahrenheit(37)), 37)

    def test_negative(self):
        assert celsius_to_fahrenheit(-40) == -40


# --- kg_to_lb / lb_to_kg ---


class TestWeight:
    def test_kg_to_lb(self):
        assert math.isclose(kg_to_lb(1), 2.20462)

    def test_lb_to_kg(self):
        assert math.isclose(lb_to_kg(2.20462), 1, abs_tol=1e-4)

    def test_kg_zero(self):
        assert kg_to_lb(0) == 0

    def test_kg_negative_raises(self):
        with pytest.raises(ValueError):
            kg_to_lb(-1)

    def test_lb_negative_raises(self):
        with pytest.raises(ValueError):
            lb_to_kg(-1)


# --- km_to_miles / miles_to_km ---


class TestDistance:
    def test_km_to_miles(self):
        assert math.isclose(km_to_miles(1), 0.621371)

    def test_miles_to_km(self):
        assert math.isclose(miles_to_km(1), 1.60934, abs_tol=1e-3)

    def test_zero(self):
        assert km_to_miles(0) == 0

    def test_km_negative_raises(self):
        with pytest.raises(ValueError):
            km_to_miles(-1)

    def test_miles_negative_raises(self):
        with pytest.raises(ValueError):
            miles_to_km(-1)


# --- bytes_to_human ---


class TestBytesToHuman:
    def test_bytes(self):
        assert bytes_to_human(500) == "500 B"

    def test_kilobytes(self):
        assert bytes_to_human(1536) == "1.5 KB"

    def test_megabytes(self):
        assert bytes_to_human(1048576) == "1.0 MB"

    def test_gigabytes(self):
        assert bytes_to_human(1073741824) == "1.0 GB"

    def test_zero(self):
        assert bytes_to_human(0) == "0 B"

    def test_terabytes(self):
        assert bytes_to_human(1099511627776) == "1.0 TB"

    def test_petabytes(self):
        assert bytes_to_human(1125899906842624) == "1.0 PB"

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            bytes_to_human(-1)


# --- flatten_dict ---


class TestFlattenDict:
    def test_basic(self):
        result = flatten_dict({"a": {"b": 1, "c": 2}})
        assert result == {"a.b": 1, "a.c": 2}

    def test_deep_nesting(self):
        result = flatten_dict({"a": {"b": {"c": 1}}})
        assert result == {"a.b.c": 1}

    def test_custom_separator(self):
        result = flatten_dict({"a": {"b": 1}}, separator="/")
        assert result == {"a/b": 1}

    def test_empty_dict(self):
        assert flatten_dict({}) == {}

    def test_flat_dict(self):
        assert flatten_dict({"a": 1, "b": 2}) == {"a": 1, "b": 2}


# --- deep_merge ---


class TestDeepMerge:
    def test_basic(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested(self):
        base = {"a": {"b": 1, "c": 2}}
        override = {"a": {"c": 3, "d": 4}}
        assert deep_merge(base, override) == {"a": {"b": 1, "c": 3, "d": 4}}

    def test_non_mutating(self):
        base = {"a": 1}
        deep_merge(base, {"b": 2})
        assert base == {"a": 1}

    def test_empty(self):
        assert deep_merge({}, {"a": 1}) == {"a": 1}


# --- safe_json_loads ---


class TestSafeJsonLoads:
    def test_valid_json(self):
        assert safe_json_loads('{"a": 1}') == {"a": 1}

    def test_invalid_json(self):
        assert safe_json_loads("not json") is None

    def test_custom_default(self):
        assert safe_json_loads("bad", default={}) == {}

    def test_none_input(self):
        assert safe_json_loads(None, default="fallback") == "fallback"  # type: ignore[arg-type]

    def test_list(self):
        assert safe_json_loads("[1, 2, 3]") == [1, 2, 3]
