def calculate_age(birth_year):
    current_year = 2026
    age = current_year - birth_year
    return age

def login(username, pwd):
    uname = 'admin'
    password = 1234
    if username == uname and pwd == password:
        print("Login success")
    else:
        print("Failed")

def tabel_perkalian(n):
    for i in range(1, 11):
        print(f" {n} x {i} = {n * i}")

def luas_persegi(p, l):
    return p * l

umur = calculate_age(1982)
print(umur)


login("biji",3333)

tabel_perkalian(3)
hasill=luas_persegi(20,3)
print(hasill)