
import re
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:
    # \b\d+\.\d+\b — для дійсних чисел з точкою
    # \b\d+\b — для цілих чисел
    pattern = r"(?<=\s)\d+(?:\.\d+)?(?=\s|$)"
    
    for match in re.finditer(pattern, text):
        num_str = match.group()
        yield float(num_str)

def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    return sum(func(text))

text = "Загальний дохід працівника складається з декількох частин: \n" \
"1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."

total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")