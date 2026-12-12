import sqlite3
import uuid

from pathlib import Path
from datetime import datetime, timezone
from PIL import Image

from modules.image_recognition import (
    calculate_sha256,
    calculate_dhash,
    hamming_distance
)


BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "output" / "image_registry.db"


def get_connection():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS image_registry (
                image_id TEXT PRIMARY KEY,
                image_name TEXT NOT NULL,
                sha256 TEXT NOT NULL UNIQUE,
                dhash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def register_image(image: Image.Image, image_name: str, file_bytes: bytes):
    if image is None:
        raise ValueError("Gambar tidak boleh kosong.")

    if not image_name.strip():
        raise ValueError("Nama gambar tidak boleh kosong.")

    sha256 = calculate_sha256(file_bytes)
    dhash = calculate_dhash(image)

    image_id = str(uuid.uuid4())

    created_at = datetime.now(timezone.utc).isoformat()

    initialize_database()

    with get_connection() as connection:
        existing = connection.execute(
            "SELECT image_id FROM image_registry WHERE sha256 = ?",
            (sha256,)
        ).fetchone()

        if existing:
            return {
                "registered": False,
                "reason": "duplicate",
                "image_id": existing[0]
            }

        connection.execute("""
            INSERT INTO image_registry (
                image_id,
                image_name,
                sha256,
                dhash,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            image_id,
            image_name.strip(),
            sha256,
            dhash,
            created_at
        ))

    return {
        "registered": True,
        "image_id": image_id,
        "sha256": sha256,
        "dhash": dhash,
        "created_at": created_at
    }


def find_similar_images(image: Image.Image, threshold: int = 8):
    if not 0 <= threshold <= 64:
        raise ValueError("Threshold harus antara 0 dan 64.")

    target_hash = calculate_dhash(image)

    initialize_database()

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT image_id, image_name, dhash, created_at
            FROM image_registry
        """).fetchall()

    results = []

    for image_id, image_name, stored_hash, created_at in rows:
        distance = hamming_distance(target_hash, stored_hash)

        if distance <= threshold:
            results.append({
                "image_id": image_id,
                "image_name": image_name,
                "distance": distance,
                "created_at": created_at
            })

    return sorted(results, key=lambda item: item["distance"])


def list_registered_images():
    initialize_database()

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT image_id, image_name, sha256, dhash, created_at
            FROM image_registry
            ORDER BY created_at DESC
        """).fetchall()

    return [
        {
            "image_id": row[0],
            "image_name": row[1],
            "sha256": row[2],
            "dhash": row[3],
            "created_at": row[4]
        }
        for row in rows
    ]
