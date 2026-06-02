try:
    angka = int(input("Masukkan angka : "))
    print(f"Angka yang di masukkan : {angka}")

except ValueError:
    print("Error: Harus memasukkan angka")


try:
    angka1 = int(input("Angka pertama: "))
    angka2 = int(input("Angka kedua: "))

    hasil = angka1 / angka2

    print(hasil)

except ZeroDivisionError:
    print("Tidak bisa membagi dengan nol")

except ValueError:
    print("Input harus berupa angka")

try:
    with open("catatana.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("Fila tidak ditemukan")

