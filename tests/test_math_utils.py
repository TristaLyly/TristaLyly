"""Tests for src.utils.math_utils."""

import math

import pytest

from src.utils.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    normalize,
    standard_deviation,
)


# --- clamp ---


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_minimum(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_maximum(self):
        assert clamp(15, 0, 10) == 10

    def test_at_minimum(self):
        assert clamp(0, 0, 10) == 0

    def test_at_maximum(self):
        assert clamp(10, 0, 10) == 10

    def test_invalid_range_raises(self):
        with pytest.raises(ValueError, match="minimum must be <= maximum"):
            clamp(5, 10, 0)


# --- factorial ---


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_ten(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            factorial(-1)


# --- fibonacci ---


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_ten(self):
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_negative(self):
        assert fibonacci(-1) == []


# --- gcd ---


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(17, 13) == 1

    def test_one_zero(self):
        assert gcd(5, 0) == 5

    def test_both_zero(self):
        assert gcd(0, 0) == 0

    def test_negative_values(self):
        assert gcd(-12, 8) == 4


# --- lcm ---


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_one_zero(self):
        assert lcm(0, 5) == 0

    def test_same_number(self):
        assert lcm(5, 5) == 5


# --- is_prime ---


class TestIsPrime:
    def test_primes(self):
        for n in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 97]:
            assert is_prime(n) is True, f"{n} should be prime"

    def test_non_primes(self):
        for n in [0, 1, 4, 6, 8, 9, 10, 15, 25, 100]:
            assert is_prime(n) is False, f"{n} should not be prime"

    def test_negative(self):
        assert is_prime(-7) is False


# --- mean ---


class TestMean:
    def test_integers(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([42]) == 42.0

    def test_floats(self):
        assert math.isclose(mean([1.5, 2.5, 3.5]), 2.5)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="must not be empty"):
            mean([])


# --- median ---


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([5]) == 5

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="must not be empty"):
            median([])

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3


# --- standard_deviation ---


class TestStandardDeviation:
    def test_uniform(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert math.isclose(result, 2.0, abs_tol=1e-9)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="must not be empty"):
            standard_deviation([])


# --- normalize ---


class TestNormalize:
    def test_basic(self):
        assert normalize([0, 5, 10]) == [0.0, 0.5, 1.0]

    def test_all_same(self):
        assert normalize([3, 3, 3]) == [0.0, 0.0, 0.0]

    def test_empty(self):
        assert normalize([]) == []

    def test_two_values(self):
        assert normalize([10, 20]) == [0.0, 1.0]
