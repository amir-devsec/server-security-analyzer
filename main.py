import json
from server import Server

servers_data = [
    {"ip": "1.1.1.1", "port": 8080, "status": "online"},
    {"ip": "2.2.2.2", "port": 99999, "status": "online"},
    {"ip": "3.3.3.3", "port": 443, "status": "offline"},
    {"ip": "4.4.4.4", "port": 22, "status": "unknown"},
]

with open("servers.json", "w", encoding="utf-8") as file:
    json.dump(servers_data, file, indent=4)



with open("servers.json", "r", encoding="utf-8") as file:
    data = json.load(file)

servers=[]
for item in data:
    server = Server(item["ip"],item["port"],item["status"])
    servers.append(server)

report ={
    "safe":[],
    "unsafe":[]
}
for server in servers:
    if server.is_safe():
        report["safe"].append(server.ip)
    else:
        report["unsafe"].append(server.ip)
print(report)
with open("report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4,ensure_ascii=False)
print('отчет сохранен в report.json')