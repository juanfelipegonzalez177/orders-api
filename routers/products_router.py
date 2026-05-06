from fastapi import APIRouter, HTTPException
from repositories import orders_repository

router = APIRouter(prefix="/api/v1/products", tags=["Products"])

def _get_all_products():
    orders = orders_repository.get_all()
    seen = {}
    for order in orders:
        for item in order.get("items", []):
            p = item["product"]
            if p["id"] not in seen:
                seen[p["id"]] = p
    return list(seen.values())

@router.get("")
def list_products():
    return _get_all_products()

@router.get("/{product_id}")
def get_product(product_id: int):
    products = _get_all_products()
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        raise HTTPException(status_code=404, detail=f"Producto {product_id} no encontrado")
    return product