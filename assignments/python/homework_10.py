def get_user():
    dic = {
        "username": "ghost",
        "password": "kali",
        "hostname": "kali",
        "os": "kali linux",
        "mobile": "mi a1",
        "work": "hacking",
        "cpu": "i7-3770",
        "gpu": "igpu",
        "ram": "8gb",
        "storage": "128gb ssd",
    }
    return dic
result = get_user()
print(result.get(input("Enter your key: "), "Not Found"))