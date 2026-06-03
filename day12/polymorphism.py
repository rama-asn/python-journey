# polymorphism
from abc import ABC, abstractclassmethod


class Device(ABC):

    @abstractclassmethod
    def backup(self):
        #print("Backup device configuration")
        pass
    
    @abstractclassmethod
    def show_info(self):
        pass


class Firewall(Device):
    def backup(self):
        print("Backup firewall config")


class Server(Device):
    def backup(self):
        print("Backup server system")


class Switch(Device):
    def backup(self):
        print("Backup switch VLAN")


#device = Device()
devices = [
    Firewall(),
    Server(),
    Switch(),
]

for device in devices:
    device.backup()
