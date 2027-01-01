"""Scientific engine, unit converter, and history logger for Python Calculator (v2.0).

Zero external dependencies.
"""

import math
from dataclasses import dataclass, field
from typing import List


@dataclass
class CalculatorSession:
    """Tracks calculation history with scientific operations and conversions."""

    history: List[str] = field(default_factory=list)

    def _record(self, expr: str, result: float) -> float:
        self.history.append(f"{expr} = {result}")
        return result

    def sqrt(self, x: float) -> float:
        if x < 0:
            raise ValueError("Cannot compute square root of a negative number.")
        return self._record(f"sqrt({x})", round(math.sqrt(x), 8))

    def factorial(self, n: int) -> int:
        if not isinstance(n, int) or n < 0:
            raise ValueError("Factorial requires a non-negative integer.")
        val = math.factorial(n)
        self.history.append(f"{n}! = {val}")
        return val

    def percentage(self, part: float, whole: float) -> float:
        if whole == 0:
            raise ZeroDivisionError("Whole value cannot be zero.")
        return self._record(f"{part}/{whole}%", round((part / whole) * 100, 4))

    def sin_deg(self, deg: float) -> float:
        return self._record(f"sin({deg}deg)", round(math.sin(math.radians(deg)), 8))

    def cos_deg(self, deg: float) -> float:
        return self._record(f"cos({deg}deg)", round(math.cos(math.radians(deg)), 8))

    def log10(self, x: float) -> float:
        if x <= 0:
            raise ValueError("Logarithm input must be positive.")
        return self._record(f"log10({x})", round(math.log10(x), 8))

    def gcd(self, a: int, b: int) -> int:
        val = math.gcd(a, b)
        self.history.append(f"gcd({a}, {b}) = {val}")
        return val

    def lcm(self, a: int, b: int) -> int:
        val = math.lcm(a, b)
        self.history.append(f"lcm({a}, {b}) = {val}")
        return val

    def convert_temp(self, value: float, from_unit: str, to_unit: str) -> float:
        f = from_unit.upper()
        t = to_unit.upper()
        if f == t:
            return round(value, 4)
        if f == "C" and t == "F":
            return self._record(f"{value}C->F", round(value * 9 / 5 + 32, 4))
        if f == "F" and t == "C":
            return self._record(f"{value}F->C", round((value - 32) * 5 / 9, 4))
        if f == "C" and t == "K":
            return self._record(f"{value}C->K", round(value + 273.15, 4))
        raise ValueError(f"Unsupported temperature conversion: {from_unit} -> {to_unit}")

    def clear_history(self) -> None:
        self.history.clear()
