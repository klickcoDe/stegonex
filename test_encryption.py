from modules.encryption import encrypt_message, decrypt_message

pesan = "Halo, ini pesan rahasia dari StegoNex!"
password = "StegoNex-Password-2026"

print("=== PROSES ENKRIPSI ===")

encrypted = encrypt_message(pesan, password)

print("Pesan asli :", pesan)
print("Ciphertext :", encrypted.hex())
print("Ukuran data:", len(encrypted), "byte")

print("\n=== PROSES DEKRIPSI ===")

decrypted = decrypt_message(encrypted, password)

print("Hasil dekripsi:", decrypted)

print("\n=== VERIFIKASI ===")

assert pesan == decrypted
print("BERHASIL: Pesan asli dan hasil dekripsi sama.")

print("\n=== UJI PASSWORD SALAH ===")

try:
    decrypt_message(encrypted, "password-salah")
    raise AssertionError("Password salah seharusnya ditolak.")
except ValueError as error:
    print("BERHASIL:", error)
