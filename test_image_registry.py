from PIL import Image, ImageDraw

from modules.image_registry import (
    initialize_database,
    register_image,
    find_similar_images,
    list_registered_images
)


# Membuat gambar pengujian
image = Image.new("RGB", (300, 200), "white")
draw = ImageDraw.Draw(image)
draw.rectangle((50, 40, 250, 160), fill="blue")

# Membuat byte gambar PNG
import io

buffer = io.BytesIO()
image.save(buffer, format="PNG")
image_bytes = buffer.getvalue()


print("===== TEST 1: DATABASE =====")

initialize_database()
print("Database berhasil diinisialisasi.")


print("\n===== TEST 2: REGISTER IMAGE =====")

result = register_image(
    image=image,
    image_name="Gambar Pengujian StegoNex",
    file_bytes=image_bytes
)

print(result)

if result["registered"]:
    print("Registrasi berhasil.")
else:
    print("Gambar sudah terdaftar:", result["image_id"])


print("\n===== TEST 3: DUPLICATE DETECTION =====")

duplicate = register_image(
    image=image,
    image_name="Gambar Pengujian Duplikat",
    file_bytes=image_bytes
)

print(duplicate)

assert duplicate["registered"] is False
assert duplicate["reason"] == "duplicate"

print("Deteksi duplikat berhasil.")


print("\n===== TEST 4: IMAGE SEARCH =====")

results = find_similar_images(image)

for item in results:
    print(item)

assert len(results) >= 1

print("Pencarian gambar berhasil.")


print("\n===== TEST 5: LIST REGISTERED IMAGES =====")

registered = list_registered_images()

for item in registered:
    print(item)

assert len(registered) >= 1

print("Daftar gambar berhasil ditampilkan.")


print("\nSEMUA PENGUJIAN IMAGE REGISTRY BERHASIL!")
