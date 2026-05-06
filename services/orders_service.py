from typing import List, Optional
from repositories import orders_repository

def recalculate_total(items: list) -> float:
    return round(sum(i["unitPrice"] * i["quantity"] for i in items), 2)

def get_all_orders(page: int = 1, page_size: int = 10):
    all_orders = orders_repository.get_all()
    total = len(all_orders)
    start = (page - 1) * page_size
    end = start + page_size
    return {"total": total, "page": page, "pageSize": page_size, "data": all_orders[start:end]}

def get_order(order_id: int):
    order = orders_repository.get_by_id(order_id)
    if not order:
        return None
    return order

def create_order(payload: dict):
    all_orders = orders_repository.get_all()
    new_id = max((o["id"] for o in all_orders), default=0) + 1
    payload["id"] = new_id
    payload["totalAmount"] = recalculate_total(payload.get("items", []))
    orders_repository.create(payload)
    return payload

def replace_order(order_id: int, payload: dict):
    existing = orders_repository.get_by_id(order_id)
    if not existing:
        return None
    payload["id"] = order_id
    payload["totalAmount"] = recalculate_total(payload.get("items", []))
    return orders_repository.update(order_id, payload)

def patch_order(order_id: int, fields: dict):
    existing = orders_repository.get_by_id(order_id)
    if not existing:
        return None
    existing.update(fields)
    existing["totalAmount"] = recalculate_total(existing.get("items", []))
    return orders_repository.update(order_id, existing)

def delete_order(order_id: int):
    return orders_repository.delete(order_id)

# --- Items ---
def get_items(order_id: int):
    order = orders_repository.get_by_id(order_id)
    if not order:
        return None
    return order.get("items", [])

def add_item(order_id: int, item: dict):
    order = orders_repository.get_by_id(order_id)
    if not order:
        return None
    items = order.get("items", [])
    new_item_id = max((i["id"] for i in items), default=0) + 1
    item["id"] = new_item_id
    items.append(item)
    order["items"] = items
    order["totalAmount"] = recalculate_total(items)
    orders_repository.update(order_id, order)
    return item

def patch_item(order_id: int, item_id: int, fields: dict):
    order = orders_repository.get_by_id(order_id)
    if not order:
        return None
    items = order.get("items", [])
    for i, item in enumerate(items):
        if item["id"] == item_id:
            items[i].update(fields)
            order["items"] = items
            order["totalAmount"] = recalculate_total(items)
            orders_repository.update(order_id, order)
            return items[i]
    return None

def delete_item(order_id: int, item_id: int):
    order = orders_repository.get_by_id(order_id)
    if not order:
        return None
    items = order.get("items", [])
    new_items = [i for i in items if i["id"] != item_id]
    if len(new_items) == len(items):
        return False
    order["items"] = new_items
    order["totalAmount"] = recalculate_total(new_items)
    orders_repository.update(order_id, order)
    return True