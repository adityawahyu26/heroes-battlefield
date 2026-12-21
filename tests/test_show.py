# test untuk fungsionalitas show

import unittest
from unittest.mock import patch
from battlefield.character import Player, Character
from battlefield.show import bar_hp, showHP
import io
from rich.console import Console

class TestBarHP(unittest.TestCase):
    def setUp(self):
        self.player = Player("player", 100, 10, 10)
    
    def test_bar_hp_penuh(self):
        self.player.hp = 100
        bar = bar_hp(self.player.hp, self.player.max_hp)
        self.assertEqual(bar.count('█'), 20)
        self.assertEqual(bar.count('░'), 0)
        self.assertIn("green", bar)
    
    def test_bar_hp_setengah(self):
        self.player.hp = 50
        bar = bar_hp(self.player.hp, self.player.max_hp)
        self.assertEqual(bar.count('█'), 10)
        self.assertEqual(bar.count('░'), 10)
        self.assertIn("orange", bar)
    
    def test_bar_hp_sedikit(self):
        self.player.hp = 20
        bar = bar_hp(self.player.hp, self.player.max_hp)
        self.assertEqual(bar.count('█'), 4)
        self.assertEqual(bar.count('░'), 16)
        self.assertIn("red", bar)
    
    def test_hp_sangat_kecil_tetap_tampak(self):
        bar = bar_hp(1, 100, length=10)
        self.assertEqual(bar.count("█"), 1)
    
    def test_bar_hp_habis(self):
        self.player.hp = 0
        bar = bar_hp(self.player.hp, self.player.max_hp)
        self.assertEqual(bar.count('█'), 0)
        self.assertEqual(bar.count('░'), 20)

class TestShowStatus(unittest.TestCase):
    def setUp(self):
        self.output = io.StringIO()
        console_try = Console(file=self.output, width=100, force_terminal=False, color_system=None)
        patcher = patch("battlefield.show.console", console_try)
        patcher.start()
        self.addCleanup(patcher.stop)
    
    def test_nama_dengan_kurung_siku_tampil_apa_adanya(self):
        player = Player("[bold]player", hp=100, min_damage=10, max_damage=15)
        enemy = Character("enemy", hp=100, min_damage=5, max_damage=10)
        showHP(player, enemy)
        self.assertIn("[bold]player", self.output.getvalue())
    
    def test_menampilkan_beberapa_atribut(self):
        player = Player("aditya", 100, 5, 10, potion=3)
        player.cd_burst = 2
        player.hp = 80
        enemy = Character("enemy", 100, 5, 10)
        showHP(player, enemy)
        # memastikan show menampilkan nama 
        self.assertIn("aditya", self.output.getvalue())
        # memastikan show menampilkan hp
        self.assertIn("80", self.output.getvalue())
        # memastikan show menampilkan cd_burst 
        self.assertIn("2", self.output.getvalue())
        # memastikan show menampilkan potion
        self.assertIn("3", self.output.getvalue())
        

        