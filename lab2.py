def get_valid_number(prompt: str, min_val: float, max_val: float) -> float:
    """
    Функция валидации ввода: циклически запрашивает число,
    пока оно не будет корректным (тип float и в диапазоне).
    """
    while True:
        try:
            # Запрашиваем ввод и пытаемся превратить в float
            value = float(input(prompt))
        except ValueError:
            print("Ошибка: введено не число. Попробуйте еще раз.")
            continue
        
        # Проверка на диапазон через if-elif-else (по заданию)
        if value < min_val:
            print(f"Ошибка: значение меньше допустимого ({min_val}).")
        elif value > max_val:
            print(f"Ошибка: значение больше допустимого ({max_val}).")
        else:
            return value  # Значение корректно, выходим из цикла


def calculate_power(u: float, i: float, cos_f: float) -> float:
    """Расчёт мощности: P = U * I * cosФ / 1000, кВт."""
    return (u * i * cos_f) / 1000.0


def classify_voltage(u: float) -> str:
    """Классификация напряжения через if-elif-else."""
    if u < 220:
        return "низкое напряжение"
    elif 220 <= u <= 400:
        return "нормальное напряжение"
    else:
        return "высокое напряжение"


def main():
    print("=== Расчёт мощности электропривода (Вариант 5) ===")
    
    while True:
        # Меню match-case
        print("\nВыберите режим нагрузки:")
        print("1 — активная нагрузка (cosФ = 1.0)")
        print("2 — индуктивная (cosФ = 0.85)")
        print("3 — смешанная (cosФ = 0.75)")
        print("0 — выход")
        
        choice = input("Введите номер режима (0-3): ").strip()
        
        match choice:
            case "1":
                mode_name = "активная"
                cos_f = 1.0
            case "2":
                mode_name = "индуктивная"
                cos_f = 0.85
            case "3":
                mode_name = "смешанная"
                cos_f = 0.75
            case "0":
                print("Работа завершена.")
                break
            case _:
                print("Ошибка: неверный пункт меню. Повторите ввод.")
                continue

        # Ввод данных с валидацией
        u = get_valid_number("Введите напряжение U, В (12..1000): ", 12, 1000)
        i = get_valid_number("Введите ток I, А (0.1..500): ", 0.1, 500)

        # Расчёт и вывод
        p = calculate_power(u, i, cos_f)
        voltage_class = classify_voltage(u)

        print("\n--- Результаты ---")
        print(f"Тип нагрузки:        {mode_name} (cosФ = {cos_f})")
        print(f"Мощность (P):        {p:.2f} кВт")
        print(f"Класс напряжения:    {voltage_class}")
        print("------------------\n")


if __name__ == "__main__":
    main()