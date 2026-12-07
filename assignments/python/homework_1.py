def get_target_info():
    ip = input("Enter your IP: ")
    port = int(input("Enter your port: "))
    service = input("Enter your service: ")
    target = {
        "ip": ip,
        "port": port,
        "service": service
    }
    return target
result = get_target_info()
print(result["ip"])
print(result["port"])
print(result["service"])