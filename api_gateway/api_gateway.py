from fastapi import FastAPI, Request
import httpx

app = FastAPI()

# URLs de los microservicios
USER_SERVICE_URL = "http://localhost:8001"
PRODUCT_SERVICE_URL = "http://localhost:8002"

# Función para manejar todas las solicitudes GET
@app.api_route("/{full_path:path}", methods=["GET"])
def proxy(full_path: str, request: Request):
    # Según la ruta, determinar que microservicio manejará la solucitud
    if full_path.startswith("users"):
        url = f"{USER_SERVICE_URL}/{full_path}"
    elif full_path.startswith("products"):
        url = f"{PRODUCT_SERVICE_URL}/{full_path}"
    else:
        return {"error": "Invalid path"}

    # Redirige la petición al microservicio apropiado
    with httpx.Client() as client:
        response = client.get(url, params=request.query_params)

    # Devuelve el contenido de la respuesta del servicio como JSON
    return response.json()
