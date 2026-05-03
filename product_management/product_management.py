from fastapi import FastAPI, HTTPException

app = FastAPI()

# Datos en memoria (sin base de datos)
products = [
    {"id": 1, "name": "Laptop", "price": 999.99, "stock": 10},
    {"id": 2, "name": "Teclado mecánico", "price": 79.99, "stock": 25},
    {"id": 3, "name": "Monitor 4K", "price": 349.99, "stock": 8},
]


# GET 1: Obtener todos los productos
# Ruta: /products/  → el gateway redirige aquí cuando llega /products/
@app.get("/products/")
def get_all_products():
    return products


# GET 2: Obtener un producto por su ID
# Ruta: /products/{product_id}/  → el gateway redirige aquí cuando llega /products/1/
@app.get("/products/{product_id}/")
def get_product_by_id(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Producto no encontrado")