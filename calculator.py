from dataclasses import dataclass
from turtle import screensize
from typing import List, Optional

def parse(input_str: str) -> List[str]:
    return input_str.strip().split()

@dataclass
class CalculatorState:
    screen: int = 0
    first_num: Optional[int] = None
    operation: Optional[str] = None
    start_second_num: bool = True

def handle_key_press(state:CalculatorState, key:str) -> None:
    if key.isdigit():
        num = int(key)
        if state.start_second_num:
            state.screen = num
            state.start_second_num = False
        else:
            state.screen = state.screen * 10 + num
        return
    if key in ('+', '-', '*', '/'):
        state.first_num = state.screen
        state.operation = key
        state.start_second_num = True
        return
    if key == '=':
        if state.first_num is not None and state.operation is not None:
            if state.operation == '+':
                state.screen = state.first_num + state.screen
            elif state.operation == '-':
                state.screen = state.first_num - state.screen
            elif state.operation == '*':
                state.screen = state.first_num * state.screen
            elif state.operation == '/':
                if state.screen != 0:
                    state.screen = state.first_num // state.screen
                else:
                    raise ZeroDivisionError("Division by zero")
            else:
                raise ValueError("Unknown operation")
            state.first_num = None
            state.operation = None
            state.start_second_num = True
            return
    raise ValueError(f"Unknown key: {key}")
               
def calculate(keys: List[str]) -> int:
    state = CalculatorState()
    for key in keys:
        handle_key_press(state, key)
    return state.screen



                