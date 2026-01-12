import string
import random
import os
from cryptography.fernet import Fernet

# ===============================
# PASSWORD FILE (PERMESSI)
# ===============================
def imposta_password_file():
    if not os.path.exists("file_password.txt"):
        pw = input("Imposta la password del file: ")
        with open("file_password.txt", "w") as f:
            f.write(pw)

def verifica_password_file():
    pw = input("Inserisci la password del file: ")
    with open("file_password.txt", "r") as f:
        return pw == f.read()

# ===============================
# CRITTOGRAFIA
# ===============================
def genera_chiave():
    key = Fernet.generate_key()
    with open("chiave.key", "wb") as f:
        f.write(key)

if not os.path.exists("chiave.key"):
    genera_chiave()

chiave = open("chiave.key", "rb").read()
fernet = Fernet(chiave)

# ===============================
# GENERA PASSWORD
# ===============================
def genera_password():
    lunghezza = int(input("Lunghezza password (8-16): "))
    if lunghezza < 8 or lunghezza > 16:
        print("Lunghezza non valida ❌")
        return

    motivo = input("Motivo della password (es. Email, Instagram): ")

    minuscola = random.choice(string.ascii_lowercase)
    maiuscola = random.choice(string.ascii_uppercase)
    numero = random.choice(string.digits)
    simbolo = random.choice(string.punctuation)

    Password = minuscola + maiuscola + numero + simbolo
    tutti = string.ascii_letters + string.digits + string.punctuation

    for _ in range(lunghezza - len(Password)):
        Password += random.choice(tutti)

    Password = ''.join(random.sample(Password, len(Password)))

    dati = f"{motivo} | {Password}"
    criptata = fernet.encrypt(dati.encode())

    with open("passwords.enc", "ab") as f:
        f.write(criptata + b"\n")

    print("Password generata e salvata ✔")

# ===============================
# LEGGI PASSWORD
# ===============================
def leggi_password():
    if not verifica_password_file():
        print("Accesso negato ❌")
        return

    print("\n--- PASSWORD SALVATE ---")
    with open("passwords.enc", "rb") as f:
        for riga in f:
            print(fernet.decrypt(riga).decode())

# ===============================
# MODIFICA PASSWORD
# ===============================
def modifica_password():
    if not verifica_password_file():
        print("Accesso negato ❌")
        return

    with open("passwords.enc", "rb") as f:
        righe = f.readlines()

    dati = [fernet.decrypt(r).decode() for r in righe]

    for i, d in enumerate(dati):
        print(f"{i+1}. {d}")

    scelta = int(input("Numero da modificare: ")) - 1
    nuovo_motivo = input("Nuovo motivo: ")
    nuova_password = input("Nuova password: ")

    dati[scelta] = f"{nuovo_motivo} | {nuova_password}"

    with open("passwords.enc", "wb") as f:
        for d in dati:
            f.write(fernet.encrypt(d.encode()) + b"\n")

    print("Password modificata ✔")

# ===============================
# MENU
# ===============================
imposta_password_file()

while True:
    print("\n--- MENU ---")
    print("1. Genera password")
    print("2. Mostra password")
    print("3. Modifica password")
    print("4. Esci")

    scelta = input("Scelta: ")

    if scelta == "1":
        genera_password()
    elif scelta == "2":
        leggi_password()
    elif scelta == "3":
        modifica_password()
    elif scelta == "4":
        print("Uscita 👋")
        break
    else:
        print("Scelta non valida ❌")
