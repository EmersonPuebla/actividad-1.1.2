from fastapi import FastAPI
from schemas.producto import Producto
from database import productos, productos_counter

app = FastAPI()

@app.get("/productos")
async def get_all_productos():
    if len(productos) == 0:
        return {
            "message": "No hay productos disponibles"
        }
    
    return {
            "message": f"{len(productos)} producto(s) encontrados",
            "data": productos
        }

@app.post("/productos")
async def add_producto(item: Producto):
    global productos_counter

    productos_counter += 1

    nuevo_producto = item.model_dump()
    nuevo_producto["id"] = productos_counter
    productos.append(nuevo_producto)
    return {"message": "Producto añadido", "data": nuevo_producto}