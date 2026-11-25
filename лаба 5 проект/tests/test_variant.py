import pytest
from num_series.generator import int_random_series
from num_series.stats import count_signs
from num_series.moving_average import simple_moving_average, exponential_moving_average
from num_series.deque_average import simple_moving_average_deque

# ---------------------------------------------------------
# 1. Генератор ряда (Вариант 5)
# ---------------------------------------------------------
class TestVariantGenerator:
    def test_length_and_type(self):
        # Проверка длины (2000) и типа (int)
        data = int_random_series(2000)
        assert len(data) == 2000
        assert all(isinstance(x, int) for x in data)

    def test_reproducible_with_seed(self):
        # Проверка воспроизводимости по seed
        d1 = int_random_series(100, seed=42)
        d2 = int_random_series(100, seed=42)
        assert d1 == d2

    def test_bounds(self):
        # Проверка диапазона [-50, 50]
        data = int_random_series(500, seed=1)
        assert all(-50 <= x <= 50 for x in data)

# ---------------------------------------------------------
# 2. Доп. статистический показатель (count_signs)
# ---------------------------------------------------------
class TestVariantStats:
    @pytest.mark.parametrize("data, expected", [
        ([1, -2, 0, 3, -4], {"negative": 2, "zero": 1, "positive": 2}),
        ([0, 0, 0], {"negative": 0, "zero": 3, "positive": 0}),
        ([-1, -1, -1], {"negative": 3, "zero": 0, "positive": 0}),
    ])
    def test_count_signs(self, data, expected):
        assert count_signs(data) == expected

# ---------------------------------------------------------
# 3. Скользящее сглаживание (SMA list, SMA deque, EMA)
# ---------------------------------------------------------
class TestVariantMovingAverage:
    def test_sma_list_vs_deque(self):
        # Проверка совпадения list-реализации и deque-реализации
        data = [1, 2, 3, 4, 5, 6]
        window = 3
        assert simple_moving_average(data, window) == simple_moving_average_deque(data, window)

    def test_ema_calculation(self):
        # Проверка EMA на конкретном примере
        data = [10, 20, 30]
        alpha = 0.5
        # EMA[0] = 10
        # EMA[1] = 0.5*20 + 0.5*10 = 15
        # EMA[2] = 0.5*30 + 0.5*15 = 22.5
        expected = [10.0, 15.0, 22.5]
        assert exponential_moving_average(data, alpha) == expected

# ---------------------------------------------------------
# 4. Краевой кейс варианта (k=1 и k=2)
# ---------------------------------------------------------
class TestVariantEdgeCases:
    def test_window_equals_1(self):
        # При k=1 результат SMA = исходный ряд
        data = [5, -3, 0, 10]
        assert simple_moving_average(data, 1) == data
        assert simple_moving_average_deque(data, 1) == data

    def test_window_equals_2(self):
        # При k=2 проверяем корректность расчетов (и четное окно для CMA)
        data = [1, 2, 3, 4]
        # SMA для окна 2: [1.5, 2.5, 3.5]
        expected = [1.5, 2.5, 3.5]
        assert simple_moving_average(data, 2) == expected
        assert simple_moving_average_deque(data, 2) == expected