# Mini challenge Polymorphims part 2
from abc import ABC, abstractmethod


class Device(ABC):

    def __init__(self, hostname, ip):
        self.hostname = hostname
        self.ip = ip
        self.__status = "Online"

    @abstractmethod
    def show_info(self):
        pass

    @abstractmethod
    def backup(self):
        pass

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        if value not in ["Online", "Offline", "Maintenance"]:
            print("Invalid status")
            return

        self.__status = value


class Firewall(Device):
    def show_info(self):
        print(f"Hostname    : {self.hostname}")
        print(f"IP          :{self.ip}")
        print(f"Type        : Firewall")

    def backup(self):
        print("Backup Firewall Config")


class Server(Device):
    def show_info(self):
        print(f"Hostname    : {self.hostname}")
        print(f"IP          :{self.ip}")
        print(f"Type        : Server")

    def backup(self):
        print("Backup Server Config")


class Switch(Device):
    def show_info(self):
        print(f"Hostname    : {self.hostname}")
        print(f"IP          :{self.ip}")
        print(f"Type        : Switch")

    def backup(self):
        print("Backup Switch Config")


# Polymorphism
devices = [
    Firewall("FG400D", "10.27.240.100"),
    Server("DCHO01", "10.26.240.1"),
    Switch("SW-CORE", "10.244.3.2"),
]

for device in devices:
    device.show_info()
    device.backup()
    print(f"Status      : {device.status}")
    print()
