servers = {
    "srv01": {
        "os": "Ubuntu",
        "ram": 16
    },

    "srv02": {
        "os": "Windows",
        "ram": 32
    },

    "srv03": {
        "os": "Ubuntu",
        "ram": 8
    }
}
for key, value in servers.items():
    if value["os"] == "Ubuntu" and value["ram"] >= 16:
        print(f"Server Name: {key} have OS {value['os']} and RAM {value['ram']}")