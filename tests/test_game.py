# test fungsionalitas game.py
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from rich.console import Console

from battlefield.game import main


class TestMain(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "record.json"
        self.output = io.StringIO()
        console_try = Console(
            file=self.output, width=100, force_terminal=False, color_system=None
        )
        self.install("battlefield.show.console", console_try)
        self.install("battlefield.records.FILE_RECORD", self.file)
        # Player selalu memilih "1" (serang), jadi permainan jalan tanpa input
        self.install("battlefield.battle.makeChoice", lambda: "1")
        self.install("battlefield.battle.time.sleep", lambda _: None)

    # fungsi untuk patch
    def install(self, target, replace):
        patcher = patch(target, replace)
        patcher.start()
        self.addCleanup(patcher.stop)

    # fungsi untuk mengecek mekanisme run game
    def run_game(self, *args, fresh_record=True):
        """Menjalankan main() dan mengembalikan teks keluarannya.
        Secara bawaan rekor dikosongkan dulu supaya tiap permainan identik."""
        if fresh_record:
            self.file.unlink(missing_ok=True)
        self.output.seek(0)
        self.output.truncate()
        main(list(args))
        return self.output.getvalue()

    # jika kedua args seed diisi sama maka hasilnya akan sama
    def test_seed_sama_hasil_sama(self):
        first = self.run_game("--name", "try", "--seed", "1")
        second = self.run_game("--name", "try", "--seed", "1")
        self.assertEqual(first, second)

    # args seed bernilai 0 tetap di pakai di random.seed
    def test_seed_nol_tetap_dipakai(self):
        with patch("battlefield.game.random.seed") as clone:
            self.run_game("--name", "try", "--seed", "0")
        clone.assert_called_once_with(0)

    # jika kedua args seed diisi berbeda maka hasilnya beda
    def test_seed_berbeda_hasil_berbeda(self):
        first = self.run_game("--name", "try", "--seed", "1")
        second = self.run_game("--name", "try", "--seed", "2")
        self.assertNotEqual(first, second)

    # tanpa memasukan args seed
    def test_tanpa_seed_pengacak(self):
        with patch("battlefield.game.random.seed") as clone:
            self.run_game("--name", "try")
        clone.assert_not_called()

    # jika mengisi args name maka ask_name() dilewati
    def test_args_name_melewati_ask_name(self):
        with patch("battlefield.game.ask_name") as clone:
            self.run_game("--name", "aditya")
        clone.assert_not_called()

    # args name yang berisi spasi membuat ask_name() muncul
    def test_args_name_hanya_spasi_tetap_bertanya(self):
        with patch("battlefield.game.ask_name", return_value="aditya") as clone:
            self.run_game("--name", "   ")
        clone.assert_called()

    # memastikan reset record tidak run campaign
    def test_reset_record_tidak_menjalankan_campaign(self):
        with (
            patch("battlefield.game.delete_record", return_value=True),
            patch("battlefield.game.run_campaign") as campaign,
        ):
            main(["--reset-record"])
        campaign.assert_not_called()
