import json
import os
from typing import Optional

# Ruta absoluta al archivo JSON
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "orders.json")

def _load() -> list:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def _save(data: list):
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_all() -> list:
    return _load()

def get_by_id(order_id: int) -> Optional[dict]:
    return next((o for o in _load() if o["id"] == order_id), None)

def create(order: dict) -> dict:
    data = _load()
    data.append(order)
    _save(data)
    return order

def update(order_id: int, updated: dict) -> Optional[dict]:
    data = _load()
    for i, o in enumerate(data):
        if o["id"] == order_id:
            data[i] = updated
            _save(data)
            return updated
    return None

def delete(order_id: int) -> bool:
    data = _load()
    new_data = [o for o in data if o["id"] != order_id]
    if len(new_data) == len(data):
        return False
    _save(new_data)
    return True