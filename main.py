import os
import random

from battlefield.character import Character, Player
from battlefield.records import load_record, save_record, load_enemy
from battlefield.battle import run_game
from battlefield.show import ask_name, show_record, show_result

def main():
    os.system('cls')
    print("Heroes Battlefield")
    print("------------------")

    # input data player dan enemy
    player = Player(ask_name(), hp=100, min_damage=8, max_damage=18, potion=3)
    # mengacak data enemy dari list
    enemy = Character(**random.choice(load_enemy()))
    
    # mengakses record
    record = load_record()

    # menang jika hp player lebih dari 0 dan hp enemy 0, kalah jika sebaliknya
    # menang atau kalah akan dimasukkan kedalam record
    win = run_game(player, enemy)
    if win:
        record['win'] += 1
    else:
        record['loss'] += 1
    show_result(player, win)

    # menyimpan record kedalam file record json
    save_record(record)
    show_record(record, "Live Record")

if __name__ == "__main__":
    main()