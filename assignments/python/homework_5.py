def user_info():
    uname = input("Enter your username: ")
    passwd = input("Enter your password: ")
    ip = input("Enter your IP: ")
    dic = {
        "Username": uname,
        "Password": passwd,
        "IP": ip
    }
    return dic
result = user_info()
print(result)
result["os"] = input("Enter your OS name: ")
result["mobile"] = input("Enter your mobile name: ")
print("Added result:-")
print(result)
removed = result.pop("os")
print("The removed item is: ", removed)
print("The final dictionary is: ", result)