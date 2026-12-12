from PIL import Image, ImageDraw, ImageFont

from modules.ocr import extract_text


# Membuat gambar putih
image = Image.new(
    "RGB",
    (900, 250),
    color="white"
)

draw = ImageDraw.Draw(image)

# Teks pengujian
pesan = "STEGONEX OCR TEST"

# Menggunakan font sistem
font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    48
)

draw.text(
    (40, 80),
    pesan,
    fill="black",
    font=font
)

# Simpan gambar pengujian
image.save("output/ocr_test.png")


print("=== STEGONEX OCR ===")

hasil = extract_text(
    image,
    language="eng"
)

print("Teks asli :", pesan)
print("Hasil OCR :", hasil)

print("\n=== VERIFIKASI ===")

assert "STEGONEX OCR TEST" in hasil.upper()

print("BERHASIL: OCR berhasil membaca teks!")
