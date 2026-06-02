from operation import tambah, kurang, bagi, kali, pangkat

while True:
    print("=== KALKULATOR ===")
    print()
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Pangkat")
    print("6. Keluar")
    print()
    menu = int(input("Pilih menu: "))
    print()
    if menu < 1 or menu > 6:
        print("Invalid input")
        print()
    elif menu == 6:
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
        elif menu == 5:
            print("Pangkat = ", pangkat(angka1, angka2))
            print()
