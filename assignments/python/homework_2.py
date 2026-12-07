def get_user_info():
    uname = input("Enter your username: ")
    age = input("Enter your age: ")
    email = input("Enter your e-mail: ")
    country = input("Enter your country name: ")
    #role = input("Enter your role: ")
    #Role jinishta ki sheta ami jani na.... tai eta k comment banay rakhlam.........
    user = {
        "username": uname,
        "age": age,
        "e-mail": email,
        "country": country
    }
    return user
result = get_user_info()
print(result.keys())
print(result.values())
print(result.items())