def port_info():
    port = {
        21: "FTP",
        443: "HTTPS",
        80: "HTTP",
        22: "SSH"
    }
    return port
ports = port_info()
n = int(input("Enter your port: "))
if n == 21:
    print("Your port is:", ports.get(21))
elif n == 443:
    print("Your port is:", ports.get(443))
elif n == 80:
    print("Your port is:", ports.get(80))
elif n == 22:
    print("Your port is:", ports.get(22))
else:
    print("Unknown Service")
    m = input("Do you want to add new port and service? (y/n): ")
    if m == "y":
        ports.update({input("Enter your port: "): input("Enter your service: ")})
        print(ports)
    elif m == "n":
        print("Thanks for using us")
    else:
        print("Unknown Command")