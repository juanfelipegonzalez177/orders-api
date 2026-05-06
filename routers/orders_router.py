from fastapi import APIRouter, HTTPException, Query
from services import orders_service

router = APIRouter(prefix="/api/v1/orders", tags=["Orders"])

@router.get("")
def list_orders(page: int = Query(1, ge=1), pageSize: int = Query(10, ge=1, le=100)):
    return orders_service.get_all_orders(page, pageSize)

@router.get("/{order_id}")
def get_order(order_id: int):
    order = orders_service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")
    return order

@router.post("", status_code=201)
def create_order(payload: dict):
    return orders_service.create_order(payload)

@router.put("/{order_id}")
def replace_order(order_id: int, payload: dict):
    result = orders_service.replace_order(order_id, payload)
    if not result:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")
    return result

@router.patch("/{order_id}")
def patch_order(order_id: int, fields: dict):
    result = orders_service.patch_order(order_id, fields)
    if not result:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")
    return result

@router.delete("/{order_id}", status_code=204)
def delete_order(order_id: int):
    if not orders_service.delete_order(order_id):
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")

# --- Items ---
@router.get("/{order_id}/items")
def get_items(order_id: int):
    items = orders_service.get_items(order_id)
    if items is None:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")
    return items

@router.post("/{order_id}/items", status_code=201)
def add_item(order_id: int, item: dict):
    result = orders_service.add_item(order_id, item)
    if not result:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")
    return result

@router.patch("/{order_id}/items/{item_id}")
def patch_item(order_id: int, item_id: int, fields: dict):
    result = orders_service.patch_item(order_id, item_id, fields)
    if not result:
        raise HTTPException(status_code=404, detail="Pedido o item no encontrado")
    return result

@router.delete("/{order_id}/items/{item_id}", status_code=204)
def delete_item(order_id: int, item_id: int):
    result = orders_service.delete_item(order_id, item_id)
    if result is None:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")
    if result is False:
        raise HTTPException(status_code=404, detail=f"Item {item_id} no encontrado")