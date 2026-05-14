import hashlib

# Database sederhana
database = {}

# Fungsi untuk mengubah password menjadi hash SHA-256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ======================
# REGISTRASI USER
# ======================
print("=== REGISTRASI ===")

username = input("Masukkan Username : ")
password = input("Masukkan Password : ")

# Mengubah password menjadi hash
hashed_password = hash_password(password)

# Menyimpan ke database
database[username] = hashed_password

# Menampilkan hasil hash password
print("\nData berhasil disimpan!")
print("Username :", username)
print("Hash Password :", hashed_password)

# ======================
# LOGIN USER
# ======================
print("\n=== LOGIN ===")

login_username = input("Masukkan Username : ")
login_password = input("Masukkan Password : ")

# Mengubah password login menjadi hash
login_hash = hash_password(login_password)

# Verifikasi login
if login_username in database:
    if database[login_username] == login_hash:
        print("\nStatus Login : BERHASIL")
    else:
        print("\nStatus Login : PASSWORD SALAH")
else:
    print("\nStatus Login : USERNAME TIDAK DITEMUKAN")