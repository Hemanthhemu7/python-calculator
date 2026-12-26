"""Automated tests for Python Calculator."""

import math
import pytest

import calculator


@pytest.mark.parametrize(
    "choice,a,b,expected_val,expected_sym",
    [
        ("1", 10, 5, 15, "+"),
        ("2", 10, 5, 5, "-"),
        ("3", 4, 2.5, 10.0, "*"),
        ("4", 10, 4, 2.5, "/"),
        ("5", 10, 3, 1, "%"),
        ("6", 2, 3, 8, "^"),
    ],
)
def test_calculate_operations(choice, a, b, expected_val, expected_sym):
    result, symbol = calculator.calculate(choice, a, b)
    assert math.isclose(result, expected_val)
    assert symbol == expected_sym


def test_calculate_zero_division_raises():
    with pytest.raises(ZeroDivisionError):
        calculator.calculate("4", 10, 0)


def test_calculate_zero_modulo_raises():
    with pytest.raises(ZeroDivisionError):
        calculator.calculate("5", 10, 0)


def test_calculate_invalid_choice_raises():
    with pytest.raises(ValueError):
        calculator.calculate("9", 1, 2)


def test_format_result():
    assert calculator.format_result(15.0) == "15"
    assert calculator.format_result(2.5) == "2.5"
    assert calculator.format_result(0.0) == "0"


def test_get_number_rejects_invalid_and_non_finite(monkeypatch, capsys):
    inputs = iter(["abc", "inf", "nan", " 7.5 "])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    value = calculator.get_number("Enter number: ")
    assert value == 7.5
    out = capsys.readouterr().out
    assert "valid numbers" in out
    assert "finite number" in out
