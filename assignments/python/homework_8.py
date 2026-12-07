def login_info():
    info = {
        "uname": "ghost",
        "password": "kali"
    }
    return info
log = login_info()
uname = input("Enter your username: ")
passwd = input("Enter you password: ")
if uname == log.get("uname") and passwd == log.get("password"):
    print("Login Successful")
else:
    print("Login Failed")