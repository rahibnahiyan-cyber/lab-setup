def get_target_info():
    target = {
        "ip": "192.168.1.10",
        "port": 443,
        "service": "https"
    }
    return target
result = get_target_info()
print(result)
result["hostname"] = input("Enter your hostname: ")
result["username"] = input("Enter your username: ")
print(result)
removed = result.pop("hostname")
print("Removed item: ", removed)
print(result)