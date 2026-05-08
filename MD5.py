import hashlib

def buat_md5(data):
    return hashlib.md5(data.encode()).hexdigest()

print(" CEK PERUBAHAN DATA PROFIL USER ")

nama = input("Masukkan nama: ")
email = input("Masukkan email: ")
no_hp = input("Masukkan nomor HP: ")

data_awal = nama + email + no_hp

hash_awal = buat_md5(data_awal)

print("\nDATA AWAL ")
print("Nama :", nama)
print("Email :", email)
print("No HP :", no_hp)
print("Hash MD5 Awal :", hash_awal)

print("\nMasukkan data baru untuk pengecekan perubahan")

nama_baru = input("Masukkan nama baru: ")
email_baru = input("Masukkan email baru: ")
no_hp_baru = input("Masukkan nomor HP baru: ")

data_baru = nama_baru + email_baru + no_hp_baru

hash_baru = buat_md5(data_baru)

print("\nHASIL PERBANDINGAN ")
print("Hash Lama :", hash_awal)
print("Hash Baru :", hash_baru)

if hash_awal == hash_baru:
    print("Status : Data tidak berubah")
else:
    print("Status : Data telah berubah")