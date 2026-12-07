# memanggil library unittest untuk melakukan pengujian
import unittest
from unittest.mock import patch

# memanggil tempfile dan Path dari pathlib
import tempfile
from pathlib import Path

# memanggil class 
from battlefield.character import Character, Player
from battlefield import records

# menguji beberapa fungsionalitas class Character
class TestCharacter(unittest.TestCase):
    def setUp(self):
        self.attacker = Character("Attacker", hp=100, min_damage=5, max_damage=15)
        self.target = Character("Target", hp=100, min_damage=1, max_damage=1)
    
    # menguji apa fungsi attack berfungsi
    def test_attack_mengurangi_hp_target(self):
        # patch() digunakan untuk menggantikan sementara value tertentu
        with patch("battlefield.character.random.randint", return_value = 10):
            damage = self.attacker.attack(self.target)
        # assertEqual(a, b), menguji apa a = b
        self.assertEqual(damage, 10)
        self.assertEqual(self.target.hp, 90)

    # menguji apa fungsi attack dengan tambahan parameter pengali berfungsi  
    def test_attack_dengan_pengali(self):
        with patch("battlefield.character.random.randint", return_value = 10):
            damage = self.attacker.attack(self.target, pengali= 2)
        self.assertEqual(damage, 20)
        self.assertEqual(self.target.hp, 80)
    
    # menguji apa hp target bisa minus atau 0 jika habis
    def test_hp_tidak_pernah_negatif(self):
        with patch("battlefield.character.random.randint", return_value = 150):
            self.attacker.attack(self.target)
        self.assertEqual(self.target.hp, 0)
    
    # menguji apa fungsi recover bisa melebihi hp max target
    def test_recover_tidak_melebihi_hp_max(self):
        self.target.hp = 90
        recover = self.target.recover(30)
        self.assertEqual(self.target.hp, 100)
        self.assertEqual(recover, 10)
    
    # menguji apa target apa tetap hidup walau hp nya habis
    def test_alive(self):
        self.assertTrue(self.target.alive())
        self.target.hp = 0
        self.assertFalse(self.target.alive())

# menguji beberapa fungsionalitas class Player
class TestPlayer(unittest.TestCase):
    def setUp(self):
        self.player = Player("Adityawp", hp=100, min_damage= 8, max_damage= 18, potion= 3)
    
    # memastikan kondisi awal potion = 3 dan cooldown burst = 0
    def test_kondisi_awal(self):
        self.assertEqual(self.player.potion, 3)
        self.assertEqual(self.player.cd_burst, 0)
    
    # menguji apa minum potion bisa memulihkan hp dan mengurangi jumlah potion
    def test_minum_potion_memulihkan_hp_dan_mengurangi_potion(self):
        self.player.hp = 50
        recover = self.player.drink_potion()
        self.assertEqual(recover, 30)
        self.assertEqual(self.player.hp, 80)
        self.assertEqual(self.player.potion, 2)
    
    # menguji apa saat minum potion dan potionnya habisa akan mengembalikan none
    def test_minum_potion_saat_habis_mengembalikan_none(self):
        self.player.potion = 0
        self.player.hp = 50
        self.assertIsNone(self.player.drink_potion())
        self.assertEqual(self.player.hp, 50)
    
    # menguji apa fungsi defend bisa memulihkan hp
    def test_defend_memulihkan_hp(self):
        self.player.hp = 50
        with patch("battlefield.character.random.randint", return_value = 8):
            recover = self.player.defend()
        self.assertEqual(recover, 8)
        self.assertEqual(self.player.hp, 58)
    
    # memastikan potion sama sekali tidak berkurang saat hp player penuh
    def test_potion_tidak_terbuang_saat_hp_penuh(self):
        self.player.drink_potion()
        self.assertEqual(self.player.potion, 3)

# menguji fungsionalitas burst skill
class TestBurst(unittest.TestCase):
    def setUp(self):
        self.player = Player("Adityawp", hp=100, min_damage = 10, max_damage = 10)
        self.target = Character("Enemy", hp=100, min_damage=5, max_damage=5)
    
    # memastikan burst aktif saat cooldown = 0 
    def test_burst_saat_cd_sama_dengan_0(self):
        self.player.cd_burst = 0
        damage = self.player.burst(self.target)
        self.assertEqual(damage, 20)
        self.assertEqual(self.target.hp, 80)
        self.assertEqual(self.player.cd_burst, 3)
    
    # memastikan burst gagal saat cooldown masih tersisa beberapa detik
    def test_burst_saat_cd_lebih_dari_0(self):
        self.player.cd_burst = 3
        damage = self.player.burst(self.target)
        self.assertIsNone(damage)
        self.assertEqual(self.target.hp, 100)
        self.assertEqual(self.player.cd_burst, 3)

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
        self.assertEqual(records.load_record(), {"win": 0, "loss": 0})
    
    # menguji fitur save record dan mencoba load recordnya
    def test_save_lalu_load(self):
        records.save_record({"win": 5, "loss": 3})
        self.assertEqual(records.load_record(), {"win": 5, "loss": 3})

    # menguji apa yang terjadi saat load record dan file record rusak
    def test_load_record_saat_file_rusak(self):
        # memasukkan input acak ke file json
        self.file.write_text("{{{ bukan JSON", encoding= "utf-8")
        self.assertEqual(records.load_record(), {"win": 0, "loss": 0}) 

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
            with self.subTest(enemy_name = data.get("name")):
                # memastikan setiap data enemy sesuai dengan construct Character
                enemy = Character(**data)
                # memastikan hp enemy tidak 0
                self.assertGreater(enemy.hp, 0)
                # memastikan min damage enemy lebih kecil / sama dengan max damagenya
                self.assertLessEqual(enemy.min_damage, enemy.max_damage)