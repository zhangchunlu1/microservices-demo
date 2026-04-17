from fastapi import FastAPI
import httpx
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()
Instrumentator().instrument(app).expose(app)

USER_SERVICE = "http://user-service:8000"

@app.get("/orders/{order_id}")
async def get_order(order_id: int):
    async with httpx.AsyncClient() as client:
        user_resp = await client.get(f"{USER_SERVICE}/users/1")
        user = user_resp.json()

    return {
        "order_id": order_id,
        "item": "MacBook Pro",
        "user": user
    }