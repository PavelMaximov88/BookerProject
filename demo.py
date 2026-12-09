
from core.clients.api_client import APIClient

client = APIClient()
print(client.base_url)

print(client.get("/booking/2"))

print(client.get("/booking", params={"firstname": "Jim"})[:2])

print(client.post("/auth", data={"username": "admin", "password": "password123"}))
