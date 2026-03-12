from fastapi import FastAPI
from database import clientes
from schemas.cliente import Cliente

app = FastAPI()

@app.get("/clientes")
async def get_all_clientes():
    if len(clientes) == 0:
        return {
            "message": "No se han encontrado clientes"
        }
    
    return clientes

@app.post("/clientes")
async def add_cliente(cliente: Cliente):
    clientes.append(cliente)

    return {
        "message": "Cliente añadido",
        "data": cliente
    }