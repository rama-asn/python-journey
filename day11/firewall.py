class Firewall:

    def __init__(self, hostname, ip):
        self.hostname = hostname
        self.ip = ip

    def show_info(self):

        print(f"Hostname : {self.hostname}")
        print(f"IP       : {self.ip}")


fw1 = Firewall("FG4000", "10.2.71.1")
fw2 = Firewall("CP111000", "126.0.1.1")
fw2.show_info()
