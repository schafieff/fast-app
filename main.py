from fastapi import FastAPI, HTTPException, Depends, Header
from schemas import Product, ProductCreate, User

app =FastAPI(title="My API", description="This is my API built with FastAPI", version="1.0.0")

# products = [
#     {"id": 1, "name": "Mouse", "price": 10.99},
#     {"id": 2, "name": "Keyboard", "price": 19.99},
#     {"id": 3, "name": "Monitor", "price": 115.99},
# ]
productss = {
    1: {"name": "Mouse", "price": 10.99},
    2: {"name": "Keyboard", "price": 19.99},
    3: {"name": "Monitor", "price": 115.99},
}

servicess = {
    1: {"name": "Repair", "price": 100.99},
    2: {"name": "Cleaning", "price": 50.99},
    3: {"name": "Installation", "price": 115.99},
}
# services = [
#     {"id": 1, "name": "Cleaning", "price": 50.00},
#     {"id": 2, "name": "Repair", "price": 75.00},
#     {"id": 3, "name": "Installation", "price": 100.00},
# ]

# @app.get("/products{product_id}")
# def get_product(product_id: int):
#     product = next((p for p in products if p["id"] == product_id), None)
#     if not product:
#         return {"error": "Product not found"}
#     return product

# @app.get("/services{service_id}")
# def get_service(service_id: int):
#     service = next((s for s in services if s["id"] == service_id), None)
#     if not service:
#         return {"error": "Service not found"}
#     return service

# @app.get("/products/{product_id}")
# def get_product(product_id: int):
#     # .get() looks for the key. If it's not there, it returns None.
#     product = products.get(product_id)
    
#     if not product:
#         return {"error": "Product not found"}
    
#     # We add the ID back into the response so the user sees it
#     return {"id": product_id, **product}

# @app.get("/services/{service_id}")
# def get_service(service_id: int):
#     # .get() looks for the key. If it's not there, it returns None.
#     service = services.get(service_id)
    
#     if not service:
#         return {"error": "Service not found"}
    
#     # We add the ID back into the response so the user sees it
#     return {"id": service_id, **service}products = {


# products = {   
#     1: {"name": "Mouse", "price": 10.99},
# }

# @app.post("/products/", response_model=Product)
# def create_product(product_in: ProductCreate):
#     new_id = max(products.keys()) + 1 if products else 1
    
#     # Store it in our dict
#     products[new_id] = product_in.model_dump()
    
#     # Return it (FastAPI will combine new_id and the data into a Product model)
#     return {"id": new_id, **products[new_id]}

# @app.get("/products/{product_id}", response_model=Product)
# def get_product(product_id: int):
#     item = products.get(product_id)
#     if not item:
#         raise HTTPException(status_code=404, detail="Product not found")
    
#     return {"id": product_id, **item}

#A fake databasse of allowed tokens
VALID_TOKENS = {"super-secret-key": "admin_user"}


# --- THE DEPENDENCY ---
def get_current_user(x_token: str = Header(None)):
    if x_token not in VALID_TOKENS:
        raise HTTPException(status_code=401, detail="Invalid token")
        
    # return User(username=VALID_TOKENS[token])
    return User(
        username=VALID_TOKENS[x_token], 
        email="admin@example.com"
    )
# Our in-memory "database"
products = {
    1: {"name": "Mouse", "price": 10.99}
}

@app.post("/products/", response_model=Product)
def create_product(product_in: ProductCreate):
    new_id = max(products.keys()) + 1 if products else 1
    
    # Store it in our dict
    products[new_id] = product_in.model_dump()
    
    # Return it (FastAPI will combine new_id and the data into a Product model)
    return {"id": new_id, **products[new_id]}

@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    item = products.get(product_id)
    if not item:
        raise HTTPException(status_code=404, detail="Product not found")
    
    return {"id": product_id, **item}



@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, product_update: ProductCreate):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Update the dictionary
    products[product_id] = product_update.model_dump()
    
    return {"id": product_id, **products[product_id]}


# @app.delete("/products/{product_id}")
# def delete_product(product_id: int):
#     if product_id not in products:
#         raise HTTPException(status_code=404, detail="Product not found")
    
#     del products[product_id]
#     return {"message": "Product deleted successfully"}
@app.delete("/products/{product_id}")
def delete_product(
    product_id: int, 
    current_user: User = Depends(get_current_user) # Type it here!
):
    # Now you can use dot notation! (current_user.username)
    print(f"User {current_user.username} is authorized.")
    
    if product_id not in products:
        raise HTTPException(status_code=404)
        
    del products[product_id]
    return {"message": f"Deleted by {current_user.username}"}