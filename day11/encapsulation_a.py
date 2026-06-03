# Konvesi encapsulation


class Firewall:

    def __init__(self):
        self.__password = "admin123"

    def show_password(self):
        return self.__password


fw1 = Firewall()

print(fw1.show_password())
