import os
import random

from battlefield.campaign import run_campaign, update_record
from battlefield.character import Player
from battlefield.records import load_enemy, load_record, save_record
from battlefield.show import ask_name, show_record, show_result


def main():
    os.system("cls")
    print("Heroes Battlefield")
    print("------------------")

    # input data player dan enemy
    player = Player(ask_name(), hp=100, min_damage=8, max_damage=18, potion=3)
    # menjalankan campaign
    finish, rounds = run_campaign(player, load_enemy())

    # mengakses record
    record = load_record()

    # update record dan menampilkan hasil
    update_record(record, finish, rounds)
    show_result(player, finish, rounds)

    # menyimpan record kedalam file record json
    save_record(record)
    show_record(record, "Live Record")


if __name__ == "__main__":
    main()
