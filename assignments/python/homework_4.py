def get_server_info():
    server = {
        "ip": "192.168.1.10",
        "port": 443,
        "service": "https"
    }
    return server
result = get_server_info()
print(result)
result.update({"ip": "192.168.10.100"})
result.update({"port": 22})
result.update({"hostname": "ghost"})
result.update({"username": "simon"})
print("Updated Result")
print(result)