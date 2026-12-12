import numpy as np
from PIL import Image

from modules.encryption import encrypt_message, decrypt_message


# STG1: format lama, hanya mendukung pesan terenkripsi.
# STG2: format baru, mendukung pesan terenkripsi dan tanpa password.
MAGIC_V1 = b"STG1"
MAGIC_V2 = b"STG2"

LENGTH_SIZE = 4

# Mode payload STG2
MODE_PLAIN = b"\x00"
MODE_ENCRYPTED = b"\x01"


def bytes_to_bits(data: bytes) -> np.ndarray:
    """Mengubah bytes menjadi array bit."""
    return np.unpackbits(np.frombuffer(data, dtype=np.uint8))


def bits_to_bytes(bits: np.ndarray) -> bytes:
    """Mengubah array bit menjadi bytes."""
    return np.packbits(bits).tobytes()


def encode_image(
    image: Image.Image,
    plaintext: str,
    password: str | None = None
) -> Image.Image:
    """
    Menyisipkan pesan ke gambar menggunakan LSB.

    Jika password diberikan:
        Pesan dienkripsi dengan AES-256-GCM.

    Jika password None:
        Pesan disisipkan tanpa enkripsi.
    """
    if image is None:
        raise ValueError("Gambar tidak boleh kosong.")

    if not isinstance(plaintext, str) or not plaintext:
        raise ValueError("Pesan tidak boleh kosong.")

    # Tentukan mode dan buat payload.
    if password is None:
        message_data = plaintext.encode("utf-8")
        payload = MAGIC_V2 + MODE_PLAIN + message_data
    else:
        if not password:
            raise ValueError("Password tidak boleh kosong.")

        encrypted_data = encrypt_message(plaintext, password)
        payload = MAGIC_V2 + MODE_ENCRYPTED + encrypted_data

    # Header menyimpan panjang payload dalam 4 byte.
    data = len(payload).to_bytes(LENGTH_SIZE, byteorder="big") + payload
    payload_bits = bytes_to_bits(data)

    # Konversi gambar menjadi RGB.
    image_array = np.array(image.convert("RGB"), dtype=np.uint8)
    flat = image_array.reshape(-1)

    # Pastikan kapasitas gambar mencukupi.
    if len(payload_bits) > len(flat):
        raise ValueError(
            "Pesan terlalu besar untuk gambar ini. "
            "Gunakan gambar dengan resolusi lebih besar."
        )

    # Sisipkan payload pada bit paling rendah setiap channel.
    flat[:len(payload_bits)] = (
        (flat[:len(payload_bits)] & 0xFE) | payload_bits
    )

    stego_array = flat.reshape(image_array.shape)
    return Image.fromarray(stego_array)


def get_image_mode(image: Image.Image) -> str:
    """
    Mendeteksi mode pesan berdasarkan header gambar.

    Mengembalikan:
        'password' untuk pesan terenkripsi.
        'no_password' untuk pesan tanpa enkripsi.
    """
    if image is None:
        raise ValueError("Gambar tidak boleh kosong.")

    image_array = np.array(image.convert("RGB"), dtype=np.uint8)
    flat = image_array.reshape(-1)

    header_bits = LENGTH_SIZE * 8

    if len(flat) < header_bits:
        raise ValueError("Gambar terlalu kecil atau bukan gambar StegoNex.")

    length_data = bits_to_bytes(flat[:header_bits] & 1)
    payload_length = int.from_bytes(length_data, byteorder="big")

    if payload_length <= 0:
        raise ValueError("Payload tidak valid.")

    required_bits = (LENGTH_SIZE + payload_length) * 8

    if required_bits > len(flat):
        raise ValueError("Payload tidak lengkap atau gambar telah berubah.")

    payload_bits = flat[header_bits:required_bits] & 1
    payload = bits_to_bytes(payload_bits)

    if payload.startswith(MAGIC_V1):
        return "password"

    if payload.startswith(MAGIC_V2):
        if len(payload) < 5:
            raise ValueError("Format payload tidak valid.")

        mode = payload[4:5]

        if mode == MODE_PLAIN:
            return "no_password"

        if mode == MODE_ENCRYPTED:
            return "password"

    raise ValueError("Format gambar tidak dikenali sebagai gambar StegoNex.")


def decode_image(
    image: Image.Image,
    password: str | None = None
) -> str:
    """
    Mengekstrak pesan dari gambar StegoNex.

    Password hanya diperlukan jika gambar menggunakan enkripsi.
    Format STG1 lama tetap didukung.
    """
    if image is None:
        raise ValueError("Gambar tidak boleh kosong.")

    image_array = np.array(image.convert("RGB"), dtype=np.uint8)
    flat = image_array.reshape(-1)

    header_bits = LENGTH_SIZE * 8

    if len(flat) < header_bits:
        raise ValueError("Gambar terlalu kecil atau bukan gambar StegoNex.")

    # Baca panjang payload.
    length_data = bits_to_bytes(flat[:header_bits] & 1)
    payload_length = int.from_bytes(length_data, byteorder="big")

    if payload_length <= 0:
        raise ValueError("Payload tidak valid.")

    required_bits = (LENGTH_SIZE + payload_length) * 8

    if required_bits > len(flat):
        raise ValueError("Payload tidak lengkap atau gambar telah berubah.")

    # Ambil payload dari gambar.
    payload_bits = flat[header_bits:required_bits] & 1
    payload = bits_to_bytes(payload_bits)

    # Format lama STG1: seluruh payload terenkripsi.
    if payload.startswith(MAGIC_V1):
        if password is None or not password:
            raise ValueError("Gambar ini membutuhkan password.")

        encrypted_data = payload[len(MAGIC_V1):]
        return decrypt_message(encrypted_data, password)

    # Format baru STG2.
    if payload.startswith(MAGIC_V2):
        if len(payload) < 5:
            raise ValueError("Format payload tidak valid.")

        mode = payload[4:5]
        message_data = payload[5:]

        # Pesan tanpa enkripsi.
        if mode == MODE_PLAIN:
            try:
                return message_data.decode("utf-8")
            except UnicodeDecodeError as error:
                raise ValueError("Data pesan tidak valid atau rusak.") from error

        # Pesan terenkripsi.
        if mode == MODE_ENCRYPTED:
            if password is None or not password:
                raise ValueError("Gambar ini membutuhkan password.")

            return decrypt_message(message_data, password)

    raise ValueError("Format gambar tidak dikenali sebagai gambar StegoNex.")
