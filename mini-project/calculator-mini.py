def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    return a / b


while True:
    print("=== KALKULATOR ===")
    print()
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Keluar")
    print()
    menu = int(input("Pilih menu: "))
    print()
    if menu < 1 or menu > 5:
        print("Invalid input")
        print()
    elif menu == 5:
        print("Bye")
        break
    else:
        angka1 = int(input("Angka pertama: "))
        angka2 = int(input("Angka kedua: "))
        print()
        if menu == 1:
            print("Hasil = ", tambah(angka1, angka2))
            print()
        elif menu == 2:
            print("Hasil = ", kurang(angka1, angka2))
            print()
        elif menu == 3:
            print("Hasil = ", kali(angka1, angka2))
            print()
        elif menu == 4:
            if angka2 == 0:
                print("Error: Pembagian dengan nol tidak diperbolehkan")
                print()
            else:
                print("Hasil = ", bagi(angka1, angka2))
                print()
