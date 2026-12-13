import pytest
import os
from models import make_shipment
from storage import Registry

@pytest.fixture
def reg():
    test_json = "shipments_test.json"
    if os.path.exists(test_json):
        os.remove(test_json)
    registry = Registry(test_json)
    _demo = [
        ("2026-10-05", "АИ-92", 2400, "НПЗ Омск", "жд", "доставлено"),
        ("2026-11-02", "ДТ", 5100, "Станция Войновка", "жд", "в пути"),
        ("2026-11-18", "АИ-95", 1800, "НПЗ Омск", "авто", "погрузка"),
        ("2026-11-20", "мазут М-100", 7300, "Порт Приморск", "вода", "план"),
        ("2026-11-25", "СУГ", 900, "ГНС Челябинск", "авто", "план"),
    ]
    for date, product, volume, dest, transport, status in _demo:
        registry.add(make_shipment(registry.next_id(), date, product, volume, dest, transport, status))
    yield registry
    if os.path.exists(test_json):
        os.remove(test_json)

import pytest

def test_persistence(reg):
    # Проверка, что данные и индексы перечитываются с диска
    from storage import Registry
    r2 = Registry("shipments_test.json")
    assert r2.records == reg.records
    assert r2.by_product["АИ-92"] == {1}

def test_delete_last_id(reg):
    from models import make_shipment, add_reference
    add_reference("products", "Керосин ТС-1")
    # Добавим товар, чтобы потом удалить
    rec = make_shipment(reg.next_id(), "2026-11-30", "Керосин ТС-1", 1200, "НПЗ Омск", "жд", "план")
    reg.add(rec)
    
    assert reg.delete(6) is True
    assert "Керосин ТС-1" not in reg.by_product # Ключ исчез, а не пустое множество
    assert reg.delete(999) is False

def test_edit_and_indexes(reg):
    # Редактируем статус у id=5
    assert reg.edit(5, status="погрузка") is True
    assert 5 not in reg.by_status.get("план", set())
    assert 5 in reg.by_status["погрузка"]
    assert reg.records[5]["status"] == "погрузка"

def test_remove_reference_with_links(reg):
    # Пытаемся удалить статус, который используется в id=1
    ok, reason = reg.remove_reference("statuses", "доставлено")
    assert ok is False
    assert "by_status" in reason