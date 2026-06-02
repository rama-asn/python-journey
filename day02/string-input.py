name = input("Masukkan nama Anda: ")
birth_year = int(input("Masukkan tahun lahir anda: "))
current_year = 2024
age = current_year - birth_year

if age % 2 == 0:
    odd_or_even = "genap"
else:
    odd_or_even = "ganjil"


print(f"Halo {name}, umur Anda adalah {age} tahun.")
print(f"Umur Anda adalah angka {odd_or_even}.")
