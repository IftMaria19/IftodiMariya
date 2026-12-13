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

import json
import os
from report import summary, export_summary
from storage import Registry

def test_summary(reg):
    ids = reg.all_ids()
    s = summary(reg, ids)
    
    # Контрольное равенство (сумма по продуктам == сумме по статусам)
    assert sum(s["volume_by_product"].values()) == sum(s["volume_by_status"].values()) == 17500
    # Уникальные пункты назначения
    assert s["unique_destinations"] == 4

def test_export_summary(reg):
    ids = reg.all_ids()
    s = summary(reg, ids)
    path = "summary_test.json"
    
    assert export_summary(reg, ids, path) is True
    with open(path, encoding="utf-8") as fh:
        assert json.load(fh) == s
    os.remove(path)

def test_export_empty_registry():
    empty = Registry("shipments_empty_test.json")
    path = "summary_empty.json"
    # Экспорт пустого реестра должен вернуть False и не создать файл
    assert export_summary(empty, set(), path) is False
    assert not os.path.exists(path)