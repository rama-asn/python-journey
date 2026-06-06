from abc import ABC, abstractmethod


class Device(ABC):

    def __init__(self, hostname, ip):
        self.hostname = hostname
        self.ip = ip

    @abstractmethod
    def show_info(self):
        pass


class Firewall(Device):
    def show_info(self):
        print(f"Firewall - {self.hostname} - {self.ip} ")


class Server(Device):
    def show_info(self):
        print(f"Server - {self.hostname} - {self.ip} ")


devices = []


def tambah_firewall():
    hostname = input("Masukkan hostname: ")
    ip = input("Masukkan IP: ")
    firewall = Firewall(hostname, ip)
    devices.append(firewall)
    print("Firewall berhasil ditambahkan!\n")


def tambah_server():
    hostname = input("Masukkan hostname: ")
    ip = input("Masukkan IP: ")
    server = Server(hostname, ip)
    devices.append(server)
    print("Server berhasil ditambahkan!\n")


def lihat_device():
    if not devices:
        print("Tidak ada device yang ditambahkan.\n")
        return
    for device in devices:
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
        if pilihan == 4:
            print("Bye")
            break
        elif pilihan == 1:
            tambah_firewall()
        elif pilihan == 2:
            tambah_server()
        elif pilihan == 3:
            lihat_device()

    except Exception as e:
        print(f"Terjadi error : {e}\n")
