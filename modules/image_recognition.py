import hashlib

import numpy as np
from PIL import Image


def calculate_sha256(file_bytes: bytes) -> str:
    """
    Menghasilkan SHA-256 dari byte asli sebuah file gambar.
    """
    if not isinstance(file_bytes, bytes) or not file_bytes:
        raise ValueError("Data gambar tidak boleh kosong.")

    return hashlib.sha256(file_bytes).hexdigest()


def calculate_dhash(image: Image.Image) -> str:
    """
    Menghasilkan Difference Hash (dHash) berukuran 64 bit.
    Digunakan untuk membandingkan kemiripan visual gambar.
    """
    if image is None:
        raise ValueError("Gambar tidak boleh kosong.")

    grayscale = image.convert("L")
    resized = grayscale.resize((9, 8), Image.Resampling.LANCZOS)

    pixels = np.asarray(resized, dtype=np.int16)

    differences = pixels[:, 1:] > pixels[:, :-1]
    bits = differences.flatten()

    hash_value = 0

    for bit in bits:
        hash_value = (hash_value << 1) | int(bit)

    return f"{hash_value:016x}"


def hamming_distance(hash1: str, hash2: str) -> int:
    """
    Menghitung jumlah bit yang berbeda antara dua dHash.
    """
    if len(hash1) != 16 or len(hash2) != 16:
        raise ValueError("Format dHash harus terdiri dari 16 karakter.")

    try:
        value1 = int(hash1, 16)
        value2 = int(hash2, 16)
    except ValueError as exc:
        raise ValueError("Format dHash tidak valid.") from exc

    return (value1 ^ value2).bit_count()


def compare_images(
    image1: Image.Image,
    image2: Image.Image,
    threshold: int = 8
) -> dict:
    """
    Membandingkan dua gambar berdasarkan dHash.

    Semakin kecil jarak Hamming, semakin mirip kedua gambar.
    """
    if not 0 <= threshold <= 64:
        raise ValueError("Threshold harus antara 0 dan 64.")

    hash1 = calculate_dhash(image1)
    hash2 = calculate_dhash(image2)

    distance = hamming_distance(hash1, hash2)

    return {
        "hash1": hash1,
        "hash2": hash2,
        "distance": distance,
        "threshold": threshold,
        "similar": distance <= threshold
    }
