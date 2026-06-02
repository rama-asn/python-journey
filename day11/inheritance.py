class Device:

    def __init__(self, hostname, ip):
        self.hostname = hostname
        self.ip = ip

    def show_info(self):
        print(f"Hostname : {self.hostname}")
        print(f"IP       : {self.ip}")

    def ping(self):
        print(f"Pinging : {self.ip}")


class Firewall(Device):

    def backup_config(self):
        print(f"Backup firewall {self.hostname}")


class Server(Device):

    def reboot(self):
        print(f"Server {self.hostname} rebooting...")


class Switch(Device):

    def backup_vlan(self):
        print(f"Backup VLAN switch {self.hostname}")


sw1 = Switch("SW-CORE", "10.27.1.20")
fw1 = Firewall("FGH400", "1928.7123")
server1 = Server("DC01", "10.27.1.10")

devices = [sw1, fw1, server1]

for device in devices:
    device.ping()
    print()
