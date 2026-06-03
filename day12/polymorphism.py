# polymorphism
class Device:
    def backup(self):
        print("Backup device configuration")


class Firewall(Device):
    def backup(self):
        print("Backup firewall config")


class Server(Device):
    def backup(self):
        print("Backup server system")


class Switch(Device):
    def backup(self):
        print("Backup switch VLAN")


devices = [
    Firewall(),
    Server(),
    Switch(),
]

for device in devices:
    device.backup()
