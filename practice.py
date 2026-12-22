servers = {
    "srv01": {
        "ip": "192.168.1.10",
        "os": "Ubuntu"
    },

    "srv02": {
        "ip": "192.168.1.20",
        "os": "Debian"
    }
}
for key, value in servers.items():
    print(f"{key}: {value['ip']} - {value['os']}")