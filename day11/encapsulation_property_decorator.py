# Property Decorators
class Firewall:

    def __init__(self):
        self.__status = "Online"

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):

        if value not in ["Online", "Offline"]:
            print("status tidak valid")
            return

        self.__status = value


fw1 = Firewall()
fw1.status = "Maintenance"
print(fw1.status)
