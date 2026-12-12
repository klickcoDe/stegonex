import pytesseract

from PIL import Image


SUPPORTED_LANGUAGES = {
    "ind": "Indonesia",
    "eng": "English",
    "ind+eng": "Indonesia + English"
}


def extract_text(
    image: Image.Image,
    language: str = "ind+eng"
) -> str:
    """
    Mengekstrak teks yang terlihat pada gambar
    menggunakan Tesseract OCR.
    """

    if language not in SUPPORTED_LANGUAGES:
        raise ValueError(
            "Bahasa OCR tidak didukung."
        )

    if image is None:
        raise ValueError(
            "Gambar tidak boleh kosong."
        )

    # Konversi gambar ke RGB
    image = image.convert("RGB")

    # Ekstraksi teks menggunakan Tesseract
    text = pytesseract.image_to_string(
        image,
        lang=language
    )

    return text.strip()
