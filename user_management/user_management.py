from fastapi import FastAPI, HTTPException

app = FastAPI()

# Datos en memoria (sin base de datos)
users = [
    {"id": 1, "name": "Ana García", "email": "ana@example.com"},
    {"id": 2, "name": "Carlos López", "email": "carlos@example.com"},
    {"id": 3, "name": "María Martínez", "email": "maria@example.com"},
]


# GET 1: Obtener todos los usuarios
# Ruta: /users/  → el gateway redirige aquí cuando llega /users/
@app.get("/users/")
def get_all_users():
    return users


# GET 2: Obtener un usuario por su ID
# Ruta: /users/{user_id}/  → el gateway redirige aquí cuando llega /users/1/
@app.get("/users/{user_id}/")
def get_user_by_id(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")