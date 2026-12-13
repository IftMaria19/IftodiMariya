import pytest
import os
from models import make_shipment
from storage import Registry

@pytest.fixture
def reg():
    """Фикстура: чистый реестр с демо-данными для каждого теста."""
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