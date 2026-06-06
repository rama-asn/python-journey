from abc import ABC, abstractmethod


class Device(ABC):

    def __init__(self, hostname, ip):
        self.hostname = hostname
        self.ip = ip
        self.devices = []

    @abstractmethod
    def show_info(self):
        pass


class Firewall(Device):
    def show_info(self):
        print(f"Hostname    : {self.hostname}")
        print(f"IP          :{self.ip}")
        print(f"Type        : Firewall")


class Server(Device):
    def show_info(self):
        print(f"Hostname    : {self.hostname}")
        print(f"IP          :{self.ip}")
        print(f"Type        : Server")


class TambahDevice(Device):
    def tambah_firewall(self):
        hostname = input("Masukkan hostname: ")
        ip = input("Masukkan IP: ")
        firewall = Firewall(hostname, ip)
        self.devices.append(firewall)
        print("Firewall berhasil ditambahkan!\n")

    def tambah_server(self):
        hostname = input("Masukkan hostname: ")
        ip = input("Masukkan IP: ")
        server = Server(hostname, ip)
        self.devices.append(server)
        print("Server berhasil ditambahkan!\n")

    def lihat_device(self):
        if not self.devices:
            print("Tidak ada device yang ditambahkan.\n")
            return
        for device in self.devices:
            device.show_info()
            print()


while True:
    print("1. Tambah Firewall")
    print("2. Tambah Server")
    print("3. Lihat Device")
    print("4. Keluar")

    try:
        pilihan = int(input("Pilihan: "))
        print()
        if pilihan == 3:
            print("Bye")
            break
        elif pilihan == 1:
            TambahDevice.tambah_firewall
        elif pilihan == 2:
            TambahDevice.tambah_server

    except Exception as e:
        print(f"Terjadi error : {e}\n")
