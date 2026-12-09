# validate
def _validate_n(n: int) -> None:
    "Проверка, что n - положительное число"

    "1. Явная проверка на bool"
    if isinstance(n, bool):
        raise ValueError(f'должно быть целым числом, а не логическим (получено {n!r})')

    try:
        is_positive_int = (n>0) and (int(n)==n)
    except (TypeError, ValueError) as err:
        raise ValueError(
            f'n должно быть положительным целым числом'
            f'(получено: {n!r}; причина: {err.args[0]})'
        ) from err
    if not is_positive_int:
        raise ValueError(
            f'должно быть положительным целым числом (получено {n!r})')

# три генератора
import math 
import random
from typing import List, Optional

def random_series(n: int,
                  low: float = -50.0,
                  high: float = 50.0,
                  seed: Optional[int] = None) -> List[float]:
    """Ряд из n равномерно распределённых случайных чисел на [low, high]."""
    _validate_n(n)
    if low >= high:
        raise ValueError (f'low должно быть меньше high (получено: {low} >= {high})')
    rng = random.Random(seed)
    return [rng.randint(int(low), int(high)) for _ in range(n)]

def sine_series(n: int,
                amplitude: float = 1.0,
                frequency: float = 1.0,
                noise: float = 0.0,
                seed: Optional[int] = None) -> List[float]:

    """Синусоидальный ряд с аддитивным шумом (для наглядной проверки
MA)."""
    _validate_n(n)
    rng = random.Random(seed)
    return [ amplitude * math.sin(2 * math.pi * frequency * i / n)
 + (rng.uniform(-noise, noise) if noise else 0.0) for i in range(n)]

def trend_series(n: int,
                 start: float = 0.0,
                 step: float = 1.0,
                 noise: float = 0.0,
                 seed: Optional[int] = None) -> List[float]:
    """Линейный тренд (полезно, чтобы увидеть, что MA смещается)."""
    _validate_n(n)
    rng = random.Random(seed)
    return [start + step * i + (rng.uniform(-noise, noise) if noise else 0.0)
    for i in range(n)]

def int_random_series(n: int, low: int = -50, high: int = 50, seed: int = None) -> List[int]:
    """Генерирует ряд из n целых чисел в диапазоне [low, high]."""
    _validate_n(n)
    if low >= high:
        raise ValueError(f'low должно быть меньше high (получено: {low} >= {high})')
    
    import random # Если random не импортирован в начале файла
    rng = random.Random(seed)
    return [rng.randint(int(low), int(high)) for _ in range(n)]









    



