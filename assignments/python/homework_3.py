def get_server_info():
    server = {
        "ip": "192.168.1.10",
        "port": 443,
        "service": "https"
    }
    return server
result = get_server_info()
print(result.get("ip"))
print(result.get("hostname", "Unknown"))
print(result.get("username", "Unknown"))
print(result.get("status", "Unknown"))