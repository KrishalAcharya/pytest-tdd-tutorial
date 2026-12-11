from src.calculator import Calculator


def test_add_two_positive_numbers():
    calculator = Calculator()
    assert calculator.add(2, 3) == 5