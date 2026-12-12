from PIL import Image

from modules.steganography import (
    encode_image,
    decode_image
)


# Membuat gambar RGB untuk pengujian
cover_image = Image.new(
    "RGB",
    (300, 300),
    color=(120, 160, 200)
)

pesan = "Halo! Ini pesan rahasia dari StegoNex."
password = "StegoNex-Password-2026"


print("=== STEGONEX ENCODE ===")

stego_image = encode_image(
    cover_image,
    pesan,
    password
)

stego_image.save("output/hasil_stego.png")

print("Pesan berhasil disisipkan.")
print("Gambar disimpan di output/hasil_stego.png")


print("\n=== STEGONEX DECODE ===")

# Buka kembali gambar hasil encode
saved_image = Image.open(
    "output/hasil_stego.png"
)

hasil = decode_image(
    saved_image,
    password
)

print("Pesan hasil ekstraksi:", hasil)


print("\n=== VERIFIKASI ===")

assert pesan == hasil

print("BERHASIL: Pesan berhasil dipulihkan!")


print("\n=== UJI PASSWORD SALAH ===")

try:
    decode_image(
        saved_image,
        "password-salah"
    )

    raise AssertionError(
        "Password salah seharusnya ditolak."
    )

except ValueError as error:
    print("BERHASIL:", error)
