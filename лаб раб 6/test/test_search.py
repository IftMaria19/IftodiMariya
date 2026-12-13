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

from search import multi, by_product, by_status, by_destination

def test_multi_empty(reg):
    # Поиск без критериев
    ids = multi(reg)
    assert ids == set()
    assert isinstance(ids, set)

def test_multi_one_criterion(reg):
    # Поиск только по статусу
    ids = multi(reg, status="в пути")
    assert ids == by_status(reg, "в пути") == {2}
    # Пустые критерии не должны влиять
    assert multi(reg, status="в пути", date_from=None, date_to=None) == ids

def test_copy_not_link(reg):
    # Убеждаемся, что возвращается копия множества, а не ссылка на индекс
    ids = by_product(reg, "АИ-92")
    ids.add(999)
    assert 999 not in reg.by_product["АИ-92"]
    assert reg.by_product["АИ-92"] == {1}

def test_destination_substring(reg):
    # Поиск по подстроке
    assert by_destination(reg, "Омск") == {1, 3}
    assert by_destination(reg, "Войновка") == {2}
    assert by_destination(reg, "zzz") == set()