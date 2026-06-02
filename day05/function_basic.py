def say_hello():
    print("HelloRama")

def say_hello_name(name):
    print(f"Haloo {name}")

say_hello()
say_hello_name("Jodi")
say_hello_name("Budii")
say_hello_name("Andii")

def calculate_age(year_of_birth):
    current_year = 2026
    result = current_year - year_of_birth
    return result

age = calculate_age(1982)

print(age)

def ping_device(ip_address):
    print(f"Pinging {ip_address}")

ping_device("192.27.288.1")
ping_device("202.1.2.3")
ping_device("172.16.1.1")