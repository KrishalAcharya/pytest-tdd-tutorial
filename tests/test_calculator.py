import pytest
from src.calculator import Calculator


class TestCalculator:

    @pytest.fixture
    def calculator(self):
        """Create a fresh calculator for each test."""
        return Calculator()

    def test_add_two_positive_numbers(self, calculator):
        assert calculator.add(2, 3) == 5

    def test_add_negative_numbers(self, calculator):
        assert calculator.add(-2, -3) == -5

    @pytest.mark.parametrize("a, b, expected", [
        (2, 3, 5),
        (-2, -3, -5),
        (0, 5, 5),
        (2.5, 1.5, 4.0),
        (0, 0, 0),
        (-5, 5, 0)
    ])
    def test_add_parametrized(self, calculator, a, b, expected):
        assert calculator.add(a, b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (5, 3, 2),
        (10, 7, 3),
        (-2, -5, 3),
        (0, 5, -5),
        (5, 5, 0)
    ])
    def test_subtract_parametrized(self, calculator, a, b, expected):
        assert calculator.subtract(a, b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (4, 3, 12),
        (5, 0, 0),
        (-4, 3, -12),
        (-4, -3, 12),
        (2.5, 2, 5.0)
    ])
    def test_multiply_parametrized(self, calculator, a, b, expected):
        assert calculator.multiply(a, b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (10, 2, 5.0),
        (0, 5, 0.0),
        (-10, 2, -5.0),
        (7, 2, 3.5),
        (1, 3, 1 / 3)
    ])
    def test_divide_parametrized(self, calculator, a, b, expected):
        assert calculator.divide(a, b) == pytest.approx(expected)

    def test_divide_by_zero_raises_exception(self, calculator):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calculator.divide(10, 0)