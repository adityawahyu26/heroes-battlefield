import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from battlefield import records
from battlefield.character import Character


# menguji fungsionalitas fitur record
class TestRecord(unittest.TestCase):
    def setUp(self):
        # membuat folder sementara
        tmp = tempfile.TemporaryDirectory()
        # untuk menghapus folder sementara
        self.addCleanup(tmp.cleanup)
        # file dalam folder sementara
        self.file = Path(tmp.name) / "record.json"
        # mengganti path folder record asli dengan yang sementara
        patcher = patch("battlefield.records.FILE_RECORD", self.file)
        # mengaktifkan patch
        patcher.start()
        # menghentikan patch
        self.addCleanup(patcher.stop)

    # menguji apa yang akan terjadi saat memuat record saat file record belum ada
    def test_load_record_saat_file_belum_ada(self):
        self.assertEqual(records.load_record(), records.START_RECORD)

    def test_muat_rekor_format_lama_diisi_nilai_awal(self):
        self.file.write_text('{"win": 3, "loss": 2}', encoding="utf-8")
        self.assertEqual(
            records.load_record(),
            {"win": 3, "loss": 2, "finish": 0, "highest_round": 0},
        )

    # menguji fitur save record dan mencoba load recordnya
    def test_save_lalu_load(self):
        records.save_record({"win": 5, "loss": 3})
        self.assertEqual(
            records.load_record(),
            {"win": 5, "loss": 3, "finish": 0, "highest_round": 0},
        )

    # menguji apa yang terjadi saat load record dan file record rusak
    def test_load_record_saat_file_rusak(self):
        # memasukkan input acak ke file json
        self.file.write_text("{{{ bukan JSON", encoding="utf-8")
        self.assertEqual(records.load_record(), records.START_RECORD)


# menguji fungsionalitas data enemy
class TestEnemy(unittest.TestCase):
    # fungsi yang memastikan semua data enemy dinyatakan valid
    def test_all_enemies_valid(self):
        # mengakses file json enemy melalui fungsi load_enemy()
        list = records.load_enemy()
        # memastikan list enemy tidak kosong
        self.assertGreater(len(list), 0)
        # melakukan perulangan untuk setiap data enemy
        for data in list:
            # subTest() melakukan pengujian secara terpisah dengan disertai nama datanya
            with self.subTest(enemy_name=data.get("name")):
                # memastikan setiap data enemy sesuai dengan construct Character
                enemy = Character(**data)
                # memastikan hp enemy tidak 0
                self.assertGreater(enemy.hp, 0)
                # memastikan min damage enemy lebih kecil / sama dengan max damagenya
                self.assertLessEqual(enemy.min_damage, enemy.max_damage)

    # fungsi yang memastikan hp boss yang paling banyak
    def test_urutan_menanjak_dan_bos_paling_kuat(self):
        list = records.load_enemy()
        self.assertGreaterEqual(len(list), 2)
        boss_hp = list[-1]["hp"]
        self.assertEqual(boss_hp, max(enemy["hp"] for enemy in list))
