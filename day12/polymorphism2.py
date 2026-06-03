from abc import ABC, abstractmethod


class Device(ABC):

    @abstractmethod
    def show_info(self):
        pass

    @abstractmethod
    def backup(self):
        pass


class Firewall(Device):
    def backup(self):
        print("Backup config Firewall")

    def show_info(self):
        print("Firewall Device")


class Server(Device):
    def backup(self):
        print("Backup config Firewall")

    def show_info(self):
        print("Firewall Device")


class Router(Device):
    pass


# router1 = Router()
devices = [
    Firewall(),
    Server(),
]

for device in devices:
    device.show_info()
    device.backup()