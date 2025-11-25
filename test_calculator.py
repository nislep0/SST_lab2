import pytest
from calculator import parse, calculate, CalculatorState, handle_key_press

def test_parse_keys_splits_by_space():
    input_str = "1 2 + 3 ="
    assert parse(input_str) == ["1", "2", "+", "3", "="]

def test_build_number_from_digits():
    keys = ["1", "2", "3", "0"]
    assert calculate(keys) == 1230

def test_simple_keys():
    keys = ["4", "6", "+", "5", "3", "="]
    assert calculate(keys) == 99

def test_subtraction():
    keys = ["9", "4", "-", "2", "3", "="]
    assert calculate(keys) == 71
    
def test_subtraction_resulting_in_negative():
    keys = ["2", "0", "-", "5", "0", "="]
    assert calculate(keys) == -30

def test_multiplication():
    keys = ["1", "2", "*", "3", "="]
    assert calculate(keys) == 36

def test_division():
    keys = ["8", "1", "/", "9", "="]
    assert calculate(keys) == 9

def test_division_by_zero_raises():
    keys = ["5", "0", "/", "0", "="]
    with pytest.raises(ZeroDivisionError):
        calculate(keys)

def test_division_truncates_towards_zero():
    keys = ["7", "/", "2", "="]
    assert calculate(keys) == 3

def test_screen_shows_first_number_before_operation():
    keys = ["3", "5", "+"]
    assert calculate(keys) == 35

def test_screen_shows_second_number_before_equals():
    keys = ["4", "2", "*", "2"]
    assert calculate(keys) == 2

def test_unknown_key_raises_value_error():
    state = CalculatorState()
    with pytest.raises(ValueError):
        handle_key_press(state, "A")




