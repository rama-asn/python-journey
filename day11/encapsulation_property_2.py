# property decorator
class Server:

    def __init__(self):
        self.__status = "Online"

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        if value not in ["Online", "Offline", "Maintenance"]:
            print("Status tidak valid")
            return

        self.__status = value


server1 = Server()
print(server1.status)

server1.status = "Maintenance"
print(server1.status)

server1.status = "Bakso"
print(server1.status)
