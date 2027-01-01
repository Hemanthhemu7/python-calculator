"""Unit tests for v2.0 scientific calculator module."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scientific import CalculatorSession


def test_scientific_operations_and_history():
    calc = CalculatorSession()
    assert calc.sqrt(16) == 4.0
    assert calc.factorial(5) == 120
    assert calc.percentage(25, 200) == 12.5
    assert calc.sin_deg(90) == 1.0
    assert calc.cos_deg(0) == 1.0
    assert calc.log10(1000) == 3.0
    assert calc.gcd(24, 36) == 12
    assert calc.lcm(4, 6) == 12
    assert len(calc.history) == 8

    calc.clear_history()
    assert calc.history == []


def test_unit_conversion_and_validation():
    calc = CalculatorSession()
    assert calc.convert_temp(0, "C", "F") == 32.0
    assert calc.convert_temp(212, "F", "C") == 100.0
    assert calc.convert_temp(0, "C", "K") == 273.15

    with pytest.raises(ValueError):
        calc.sqrt(-9)
    with pytest.raises(ValueError):
        calc.factorial(-1)
    with pytest.raises(ZeroDivisionError):
        calc.percentage(10, 0)
