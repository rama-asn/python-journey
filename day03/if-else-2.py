attempt = 0

while attempt < 3:
    username = input("Username: ")
    password = input("Password: ")
    if username == "rama" and password == "python123":
        print("Selamat datang Rama!")
        break
    else:
        attempt += 1
        print("Username atau password salah!")
        print(f"Percobaan ke-{attempt}")
        if attempt >= 3:
            print("Akun Anda terkunci. Silakan hubungi admin.")
