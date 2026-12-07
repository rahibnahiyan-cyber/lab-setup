def targets_info():
    targets = {
        "target1": {
        "ip": "192.168.1.10",
        "port": 443,
        },
        "target2": {
        "ip": "192.168.172.130",
        "port": 22,
        },
        "target2": {
        "ip": "192.168.162.173",
        "port": 80,
        }
    }
    return targets
result = targets_info()
print("Current results: ")
print(result)
#start
n = result.get("target1", {}).get("ip")
m = result.get("target1", {}).get("port")
x = result.get("target2", {}).get("ip")
y = result.get("target2", {}).get("port")
print(n)
print(m)
print(x)
print(y)
result.update({"target1": {"port": 8080}})
#end
print("Updated result")
print(result)


#ei tay ami vs code er co-piloter help nisi........ tai tui amk eta ekdom valo vabe bujhabi..... 
#cos ami "#start" theke "#end" porjonto code ta ai er help e korsi tai onk kisu bujhi nai........ 
#ami chai tui amk eta ekdom valo vabe bujhabi........