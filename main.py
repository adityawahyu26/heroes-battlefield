import os
import random

from battlefield.character import Character, Player
from battlefield.records import load_record, save_record, load_enemy
from battlefield.battle import run_game

def main():
    os.system('cls')
    print("Heroes Battlefield")
    print("------------------")

    # opsi untuk input username custom atau memakai default
    username = input("Masukkan nama karakter: ").strip() or "Player"

    # input data player dan enemy
    player = Player(username, hp=100, min_damage=8, max_damage=18, potion=3)
    # mengacak data enemy dari list
    enemy = Character(**random.choice(load_enemy()))
    
    # mengakses record
    record = load_record()

    # menang jika hp player lebih dari 0 dan hp enemy 0, kalah jika sebaliknya
    # menang atau kalah akan dimasukkan kedalam record
    if run_game(player, enemy):
        record['win'] += 1
        print(f"\nGAME WIN!\n{player.name} berhasil menang!") 
    else:
        record['loss'] += 1
        print(f"\nGAME OVER!\n{player.name} dikalahkan dan {enemy.name} menang!")
        
    # menyimpan record kedalam file record json
    save_record(record)
    print(f"Live Record: [{record['win']} win] | [{record['loss']} loss]")

if __name__ == "__main__":
    main()