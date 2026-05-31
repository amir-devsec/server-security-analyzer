import json

servers_data = [
    {"ip": "1.1.1.1", "port": 8080, "status": "online"},
    {"ip": "2.2.2.2", "port": 99999, "status": "online"},
    {"ip": "3.3.3.3", "port": 443, "status": "offline"},
    {"ip": "4.4.4.4", "port": 22, "status": "unknown"},
]

with open("servers.json", "w", encoding="utf-8") as file:
    json.dump(servers_data, file, indent=4)
