def tambah_catatan():
    catatan = input("Masukkan catatan: ")
    with open("notes.txt", "a") as file:
        file.write(f"{catatan}\n")


def lihat_catatan():
    with open("notes.txt", "r") as file:
        content = file.read()
        print(content, "\n")


while True:
    print("1. Tambah Catatan")
    print("2. Lihat Catatan")
    print("3. Keluar")

    pilihan = int(input("Pilihan: "))
    print()
    if pilihan < 1 or pilihan > 3:
        print("Invalid Input\n")
        continue
    elif pilihan == 3:
        print("Bye")
        break
    elif pilihan == 1:
        tambah_catatan()
    elif pilihan == 2:
        lihat_catatan()
