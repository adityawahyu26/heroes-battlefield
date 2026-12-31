# mekanisme dan logika game
import argparse
import os
import random

from battlefield.campaign import run_campaign, update_record
from battlefield.character import Player
from battlefield.records import delete_record, load_enemy, load_record, save_record
from battlefield.show import (
    ask_name,
    show_record,
    show_result,
    show_success,
    show_warning,
)


# fungsi untuk membaca parser argument yang diminta user
def make_parser():
    parser = argparse.ArgumentParser(
        prog="battlefield",
        description="heroes-battlefield: 4 round's campaign against enemy",
    )
    parser.add_argument(
        "--name",
        help="character name (pass the question)",
    )
    parser.add_argument(
        "--reset-record",
        action="store_true",
        help="delete record yang tersave, lalu exit",
    )
    parser.add_argument(
        "--seed",
        type=int,
        help="random reference value, so the game can replayed in exactly the same way",
    )
    return parser


def main(argv=None):
    os.system("cls")
    print("Heroes Battlefield")
    print("------------------")

    # jika parameter argv ada valuenya maka digunakan sebagai seed dari random
    args = make_parser().parse_args(argv)
    if args.seed is not None:
        random.seed(args.seed)

    # jika args reset record bernilai true
    if args.reset_record:
        # jika func bernilai true
        if delete_record():
            show_success("record berhasil didelete.")
        # jika func bernilai false
        else:
            show_warning("belum ada record yang bisa didelete.")
        return

    # input data player dan enemy
    name = (args.name or "").strip() or ask_name()
    player = Player(name, hp=100, min_damage=8, max_damage=18, potion=3)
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
