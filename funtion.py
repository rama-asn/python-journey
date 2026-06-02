def say_hello():
    print("Hello, Rama!")

def greet(name):
    print(f"Halo {name}!")

say_hello()
greet("Budi")
greet("Sitii")

def add(a, b):
    return a + b

result = add(5, 3)
print(f"Hasil penjumlahan: {result}")

def check_even(number):
    if number % 2 == 0:
        return "Genap"
    else:
        return "Ganjil"

print(check_even(10))
print(check_even(7))
