from fastapi import FastAPI
import uvicorn

app =FastAPI(title="My API", description="This is my API built with FastAPI", version="1.0.0")

products = [
    {"id": 1, "name": "Mouse", "price": 10.99},
    {"id": 2, "name": "Keyboard", "price": 19.99},
    {"id": 3, "name": "Monitor", "price": 115.99},
]

services = [
    {"id": 1, "name": "Cleaning", "price": 50.00},
    {"id": 2, "name": "Repair", "price": 75.00},
    {"id": 3, "name": "Installation", "price": 100.00},
]

@app.get("/products{product_id}")
def get_product(product_id: int):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return {"error": "Product not found"}
    return product

@app.get("/services{service_id}")
def get_service(service_id: int):
    service = next((s for s in services if s["id"] == service_id), None)
    if not service:
        return {"error": "Service not found"}
    return service
