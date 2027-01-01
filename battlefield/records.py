"""Membaca dan menulis data game dalam format JSON."""

import json
from pathlib import Path

from battlefield.show import show_warning

FOLDER = Path(__file__).parent.parent
# path record.json yang satu folder dengan main.py
FILE_RECORD = FOLDER / "record.json"
DATA_ENEMY = FOLDER / "data" / "enemy.json"  # file json untuk data enemy
# Nilai awal tiap kunci rekor. Menambah kunci baru di sini aman untuk file lama.
START_RECORD = {"win": 0, "loss": 0, "finish": 0, "highest_round": 0}


# fungsi untuk memuat dan mengakses file record json
def load_record():
    try:
        with open(FILE_RECORD, encoding="utf-8") as f:
            data = json.load(f)
            return {
                key: int(data.get(key, value)) for key, value in START_RECORD.items()
            }
    except (OSError, ValueError, TypeError, AttributeError):
        return dict(START_RECORD)


# fungsi untuk menyimpan record ke file json
def save_record(record):
    try:
        with open(FILE_RECORD, "w", encoding="utf-8") as f:
            json.dump(record, f, indent=2)
    except OSError:
        show_warning("Warning: Record tidak bisa disimpan")


# fungsi untuk memuat dan mengakses file enemy json
def load_enemy():
    with open(DATA_ENEMY, encoding="utf-8") as f:
        return json.load(f)


# Menghapus file rekor. Return True jika file yang dihapus.
def delete_record():
    try:
        FILE_RECORD.unlink()
    except FileNotFoundError:
        return False
    return True
