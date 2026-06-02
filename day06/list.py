dns_server = ["Google DNS", "Cloudflare DNS", "OpenDNS"]

device1 = {
    "hostname": "FW-01",
    "ip": "192.178.1.1",
    "vendor": "Fortinet",
    "status": "online",
}


person1 = {
    "name": "Rama",
    "age": "44",
    "Role": "IT Operation",
}


firewall = {
    "hostname": "FGT400E",
    "ip": "10.27.1.1",
    "vendor": "Fortinet",
    "status": "Online",
}


devices = [
    {"hostname": "FW01", "ip": "10.27.1.1"},
    {"hostname": "SW01", "ip": "10.27.1.2"},
    {"hostname": "AP01", "ip": "10.27.1.3"},
]


def show_device(device1):
    for item in device1:
        for key, value in item.items():
            print(f"{key} : {value}")
        print("")


def show_device2(devices):
    for device in devices:
        print(f" Hostname : {device["hostname"]}")
        print(f"IP      :{device["ip"]}")
        print()


show_device2(devices)


coordinates = (10, 20)

print(coordinates[0])