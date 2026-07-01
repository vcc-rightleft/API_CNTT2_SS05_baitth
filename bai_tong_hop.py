from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000.0},
    {"id": 2, "name": "Mouse", "price": 300000.0}
]

class ProductSchema(BaseModel):
    name: str
    price: float

@app.get("/products")
def get_all_products():
    return products

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product_data: ProductSchema):
    if not product_data.name or product_data.name.strip() == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Product name cannot be empty"
        )
        
    if product_data.price <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Price must be greater than 0"
        )
        
    new_id = 1
    if products:
        new_id = products[-1]["id"] + 1
        
    new_product = {
        "id": new_id,
        "name": product_data.name,
        "price": product_data.price
    }
    
    products.append(new_product)
    return new_product

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    target_product = None
    for product in products:
        if product["id"] == product_id:
            target_product = product
            break
            
    if target_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
        
    products.remove(target_product)
    return {
        "message": "Product deleted successfully"
    }