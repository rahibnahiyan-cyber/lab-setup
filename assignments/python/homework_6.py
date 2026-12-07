def server_config():
    hostname = input("Enter your Hostname: ")
    ip = input("Enter your IP address: ")
    port = input("Enter your port: ")
    protocol = input("Enter your protocol: ")
    status = input("Enter the status: ")
    uname = input("Enter your username: ")
    server_dic = {
        "hostname": hostname,
        "ip": ip,
        "port": port,
        "protocol": protocol,
        "status": status,
        "username": uname
    }
    return server_dic
server = server_config()
print(server)
n = input("Do you want to update these information? (y/n): ")
if n == "y":
    hostname = input("Enter your hostname: ")
    ip = input("Enter your IP: ")
    port = input("Enter your port: ")
    protocol = input("Enter your protocol: ")
    status = input("Enter the status: ")
    uname = input("Enter your username: ")
    server.update({"hostname": hostname})
    server.update({"ip": ip})
    server.update({"port": port})
    server.update({"protocol": protocol})
    server.update({"status": status})
    server.update({"username": uname})
    print(server)
elif n == "n":
    print(server)
else:
    print("Unknown Input")