import os
import time

from battlefield.records import load_record
from battlefield.show import (
    makeChoice,
    show_attack,
    show_early,
    show_record,
    show_recover,
    showHP,
)


def run_game(player, enemy):
    """Menjalankan pertarungan sampai salah satu kalah.
    Mengembalikan True kalau player menang."""

    os.system("cls")
    show_early(player, enemy)
    time.sleep(3)

    # Hitung mundur di bawah teks pertama
    for i in range(5, 0, -1):
        os.system("cls")
        print(f"\nMenghubungkan ke server dalam {i}...", end="\r")
        time.sleep(1)

    # Bersihkan layar setelah hitungan selesai
    os.system("cls")

    while player.alive() and enemy.alive():
        os.system("cls")
        print("Arena Pertarungan")
        print("=================")

        record = load_record()
        show_record(record, "Record")

        showHP(player, enemy)
        choice = makeChoice()

        # berdasarkan choice akan ada beberapa kondisi
        if choice == "1":
            damage = player.attack(enemy)
            show_attack(player, damage)

        elif choice == "2":
            recover = player.defend()
            show_recover(player, recover, "defending")

        elif choice == "3":
            # memanggil fungsi potion
            recover = player.drink_potion()
            # jika hp penuh tidak bisa pakai potion
            if recover == 0:
                print("\n[Player] HP masih penuh, silahkan coba aksi lainnya")
                time.sleep(2)
                continue
            # jika potion habis
            if recover is None:
                print("\n[Player] Potion Habis! Silahkan coba aksi lainnya!")
                time.sleep(2)
                continue
            # jika potion berhasil digunakan
            show_recover(player, recover, "drink potion")

        elif choice == "4":
            # fitur burst dengan attack dan pengali 2 untuk burst skill
            burst = player.burst(enemy)
            # jika cooldown masih ada maka akan continue
            if burst is None:
                print(
                    f"\n[Player] Burst Skill cooldown {player.cd_burst}s,"
                    "\nsilahkan pilih aksi lain!"
                )
                time.sleep(2)
                continue
            show_attack(player, burst, "use burst skill")

        # musuh akan terus menyerang selama hp nya lebih dari 0
        if enemy.alive():
            dmg = enemy.attack(player)
            show_attack(enemy, dmg)

        if player.cd_burst > 0:
            player.cd_burst -= 1

        time.sleep(3)

    return player.alive()
