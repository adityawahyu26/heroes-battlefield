"""Pengujian untuk fungsionalitas mode kampanye."""

import unittest
from unittest.mock import patch

from battlefield import campaign
from battlefield.character import Player


class TestSiapkanRondeBerikutnya(unittest.TestCase):
    def setUp(self):
        self.player = Player(
            "aditya",
            hp=100,
            min_damage=5,
            max_damage=10,
            potion=1,
        )

    def test_hp_potion_dan_cooldown_diperbarui(self):
        self.player.hp = 50
        self.player.cd_burst = 2

        campaign.setup_next_round(self.player)

        self.assertEqual(self.player.hp, 75)
        self.assertEqual(self.player.potion, 2)
        self.assertEqual(self.player.cd_burst, 0)

    def test_hp_tidak_melebihi_maksimal(self):
        self.player.hp = 95

        campaign.setup_next_round(self.player)

        self.assertEqual(self.player.hp, 100)


class TestPerbaruiRekor(unittest.TestCase):
    def setUp(self):
        self.record = {
            "win": 0,
            "finish": 0,
            "loss": 0,
            "highest_round": 0,
        }

    def test_kampanye_tamat(self):
        campaign.update_record(self.record, finish=True, achieved_round=4)

        self.assertEqual(self.record["win"], 4)
        self.assertEqual(self.record["finish"], 1)
        self.assertEqual(self.record["loss"], 0)
        self.assertEqual(self.record["highest_round"], 4)

    def test_kalah_di_ronde_ketiga(self):
        campaign.update_record(self.record, finish=False, achieved_round=3)

        self.assertEqual(self.record["win"], 2)
        self.assertEqual(self.record["finish"], 0)
        self.assertEqual(self.record["loss"], 1)
        self.assertEqual(self.record["highest_round"], 3)

    def test_ronde_tertinggi_tidak_pernah_turun(self):
        self.record["highest_round"] = 4

        campaign.update_record(self.record, finish=False, achieved_round=3)

        self.assertEqual(self.record["highest_round"], 4)


class TestJalankanKampanye(unittest.TestCase):
    def setUp(self):
        self.player = Player(
            "aditya",
            hp=100,
            min_damage=5,
            max_damage=10,
            potion=1,
        )
        # Character ditiru dalam pengujian, jadi data musuh tidak perlu
        # membuat objek Character sungguhan.
        self.enemies = [{}, {}, {}]

    @patch("battlefield.campaign.show_round")
    @patch("battlefield.campaign.show_between_rounds")
    @patch("battlefield.campaign.setup_next_round")
    @patch("battlefield.campaign.Character")
    @patch("battlefield.campaign.run_game")
    def test_kampanye_tamat(
        self,
        mock_run_game,
        mock_character,
        mock_setup_next_round,
        mock_show_between_rounds,
        mock_show_round,
    ):
        mock_run_game.side_effect = [True, True, True]

        result = campaign.run_campaign(self.player, self.enemies)

        self.assertEqual(result, (True, 3))
        self.assertEqual(mock_run_game.call_count, 3)
        self.assertEqual(mock_character.call_count, 3)
        self.assertEqual(mock_setup_next_round.call_count, 2)
        self.assertEqual(mock_show_round.call_count, 3)
        self.assertEqual(mock_show_between_rounds.call_count, 2)

    @patch("battlefield.campaign.show_round")
    @patch("battlefield.campaign.show_between_rounds")
    @patch("battlefield.campaign.setup_next_round")
    @patch("battlefield.campaign.Character")
    @patch("battlefield.campaign.run_game")
    def test_kalah_di_ronde_ketiga(
        self,
        mock_run_game,
        mock_character,
        mock_setup_next_round,
        mock_show_between_rounds,
        mock_show_round,
    ):
        mock_run_game.side_effect = [True, True, False]

        result = campaign.run_campaign(self.player, self.enemies)

        self.assertEqual(result, (False, 3))
        self.assertEqual(mock_run_game.call_count, 3)
        self.assertEqual(mock_character.call_count, 3)
        self.assertEqual(mock_setup_next_round.call_count, 2)
        self.assertEqual(mock_show_round.call_count, 3)
        self.assertEqual(mock_show_between_rounds.call_count, 2)
