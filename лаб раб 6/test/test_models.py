import pytest
from models import make_shipment, add_reference, remove_reference, PRODUCTS

def test_add_reference_twice():
    # Добавление нового
    assert add_reference("products", "Керосин ТС-1") is True
    assert "Керосин ТС-1" in PRODUCTS
    # Повторное добавление - False
    assert add_reference("products", "Керосин ТС-1") is False
    # Несуществующий справочник - KeyError
    with pytest.raises(KeyError):
        add_reference("no_such", "x")
    # Очистка
    remove_reference("products", "Керосин ТС-1")

def test_remove_reference_logic():
    add_reference("products", "Тест-маркер")
    assert remove_reference("products", "Тест-маркер") is True
    assert remove_reference("products", "Тест-маркер") is False
    with pytest.raises(KeyError):
        remove_reference("no_such", "x")

def test_make_shipment_volume_bounds():
    # Границы объема (0; 100000]
    with pytest.raises(ValueError):
        make_shipment(99, "2026-11-30", "АИ-92", 0, "НПЗ Омск", "жд", "план")
    with pytest.raises(ValueError):
        make_shipment(99, "2026-11-30", "АИ-92", 100001, "НПЗ Омск", "жд", "план")
        
    # Валидный объем
    rec = make_shipment(99, "2026-11-30", "АИ-92", 500, "НПЗ Омск", "жд", "план")
    assert rec["volume"] == 500.0

def test_make_shipment_invalid_dicts():
    with pytest.raises(ValueError):
        make_shipment(99, "2026-11-30", "Неизвестный продукт", 100, "Омск", "жд", "план")
    with pytest.raises(ValueError):
        make_shipment(99, "2026-11-30", "АИ-92", 100, "Омск", "самолет", "план")