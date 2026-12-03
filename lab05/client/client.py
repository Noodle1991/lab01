import socket
import requests

server = "server"
url = f"http://{server}:8000/api"

print("Server:", server)
print("IP:", socket.gethostbyname(server))

response = requests.get(url, timeout=10)
response.raise_for_status()

print("HTTP status:", response.status_code)
print("Message:", response.json()["message"])

