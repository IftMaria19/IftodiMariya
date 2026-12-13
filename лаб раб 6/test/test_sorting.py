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
from sorting import sort_ids, sort_by_keys, binary_search
from search import by_destination

def test_sort_ids(reg):
    ids = {1, 2, 3}
    res = sort_ids(reg, ids, key="volume")
    # Объемы: id=1 (2400), id=2 (5100), id=3 (1800)
    assert res == [3, 1, 2]

def test_sort_by_keys(reg):
    # Сортировка по двум ключам (сначала статус, потом объем)
    ids = {1, 3}
    res = sort_by_keys(reg, ids, "status", "volume")
    # "доставлено" (id=1), потом "погрузка" (id=3)
    assert res == [1, 3]

def test_binary_search(reg):
    # Сортируем и ищем точную дату
    ids = sort_by_keys(reg, reg.all_ids(), "date")
    assert binary_search(reg, ids, "date", "2026-11-20") == 4
    assert binary_search(reg, ids, "date", "2026-12-31") is None

def test_bad_key_sort(reg):
    with pytest.raises(ValueError):
        sort_by_keys(reg, reg.all_ids(), "product ") # с пробелом