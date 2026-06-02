def tambah_catatan():
    catatan = input("Masukkan catatan: ")
    with open("notes.txt", "a") as file:
        file.write(f"{catatan}\n")


def lihat_catatan():
    with open("notess.txt", "r") as file:
        content = file.read()
        print(content, "\n")


while True:
    print("1. Tambah Catatan")
    print("2. Lihat Catatan")
    print("3. Keluar")

    try:
        pilihan = int(input("Pilihan: "))
        print()
        if pilihan == 3:
            print("Bye")
            break
        elif pilihan == 1:
            tambah_catatan()
        elif pilihan == 2:
            lihat_catatan()

    except Exception as e:
        print(f"Terjadi error : {e}\n")
