import os

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag


# Konfigurasi enkripsi
SALT_SIZE = 16
NONCE_SIZE = 12
KEY_SIZE = 32
ITERATIONS = 600_000


def derive_key(password: str, salt: bytes) -> bytes:
    """Menghasilkan kunci AES-256 dari password."""

    if not password:
        raise ValueError("Password tidak boleh kosong.")

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_SIZE,
        salt=salt,
        iterations=ITERATIONS,
    )

    return kdf.derive(password.encode("utf-8"))


def encrypt_message(plaintext: str, password: str) -> bytes:
    """Mengenkripsi pesan menggunakan AES-256-GCM."""

    if not plaintext:
        raise ValueError("Pesan tidak boleh kosong.")

    if not password:
        raise ValueError("Password tidak boleh kosong.")

    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)

    key = derive_key(password, salt)

    aesgcm = AESGCM(key)

    ciphertext = aesgcm.encrypt(
        nonce,
        plaintext.encode("utf-8"),
        None
    )

    # Format: SALT + NONCE + CIPHERTEXT
    return salt + nonce + ciphertext


def decrypt_message(encrypted_data: bytes, password: str) -> str:
    """Mendekripsi pesan AES-256-GCM."""

    if not password:
        raise ValueError("Password tidak boleh kosong.")

    minimum_size = SALT_SIZE + NONCE_SIZE + 16

    if len(encrypted_data) < minimum_size:
        raise ValueError("Data enkripsi tidak valid atau terlalu pendek.")

    salt = encrypted_data[:SALT_SIZE]

    nonce_start = SALT_SIZE
    nonce_end = nonce_start + NONCE_SIZE

    nonce = encrypted_data[nonce_start:nonce_end]
    ciphertext = encrypted_data[nonce_end:]

    key = derive_key(password, salt)

    aesgcm = AESGCM(key)

    try:
        plaintext = aesgcm.decrypt(
            nonce,
            ciphertext,
            None
        )

        return plaintext.decode("utf-8")

    except InvalidTag:
        raise ValueError(
            "Password salah atau data telah dimodifikasi."
        ) from None
