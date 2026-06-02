class Server:

    def __init__(self, hostname, ip, os):
        self.hostname = hostname
        self.ip = ip
        self.os = os

    def show_info(self):
        print(f"Hostname : {self.hostname}")
        print(f"IP       : {self.ip}")
        print(f"OS       : {self.os}")


server1 = Server("DC01", "10.27.1.10", "Windows Server 2022")

server1.show_info()
