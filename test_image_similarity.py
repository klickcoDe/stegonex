import io

from PIL import Image, ImageDraw

from modules.image_recognition import calculate_sha256, calculate_dhash
from modules.image_registry import register_image, find_similar_images


# Membuat gambar asli
original = Image.new("RGB", (300, 200), "white")
draw = ImageDraw.Draw(original)
draw.rectangle((50, 40, 250, 160), fill="blue")

# Membuat gambar dengan ukuran berbeda
resized = original.resize((600, 400))

# Mengubah kedua gambar menjadi byte PNG
buffer_original = io.BytesIO()
original.save(buffer_original, format="PNG")
original_bytes = buffer_original.getvalue()

buffer_resized = io.BytesIO()
resized.save(buffer_resized, format="PNG")
resized_bytes = buffer_resized.getvalue()

# Menghitung identitas kedua file
sha_original = calculate_sha256(original_bytes)
sha_resized = calculate_sha256(resized_bytes)

hash_original = calculate_dhash(original)
hash_resized = calculate_dhash(resized)

print("SHA-256 asli  :", sha_original)
print("SHA-256 resize:", sha_resized)

print("\ndHash asli    :", hash_original)
print("dHash resize  :", hash_resized)

assert sha_original != sha_resized
print("\nSHA-256 berbeda: benar.")

# Memastikan gambar asli sudah terdaftar
registration = register_image(
    original,
    "Uji Kemiripan Gambar",
    original_bytes
)

print("\nRegistrasi:", registration)

# Mencari gambar versi resize
results = find_similar_images(resized, threshold=8)

print("\nHasil pencarian gambar resize:")

for result in results:
    print(result)

assert any(
    item["distance"] <= 8
    for item in results
)

print("\nPENGUJIAN KEMIRIPAN GAMBAR BERHASIL!")
