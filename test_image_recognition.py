from PIL import Image, ImageDraw

from modules.image_recognition import (
    calculate_sha256,
    calculate_dhash,
    hamming_distance,
    compare_images
)


# Membuat gambar pengujian
image1 = Image.new("RGB", (300, 200), "white")
draw = ImageDraw.Draw(image1)
draw.rectangle((50, 40, 250, 160), fill="blue")

# Membuat salinan gambar dengan ukuran berbeda
image2 = image1.resize((600, 400))

# Menguji SHA-256
file_bytes = b"STEGONEX IMAGE RECOGNITION TEST"
sha = calculate_sha256(file_bytes)

print("SHA-256:", sha)

# Menguji dHash
hash1 = calculate_dhash(image1)
hash2 = calculate_dhash(image2)

print("dHash 1:", hash1)
print("dHash 2:", hash2)

# Menguji jarak Hamming
distance = hamming_distance(hash1, hash2)

print("Hamming Distance:", distance)

# Menguji perbandingan gambar
result = compare_images(image1, image2)

print("Comparison Result:", result)

assert distance <= 8
assert result["similar"] is True

print("\nSEMUA PENGUJIAN BERHASIL!")
