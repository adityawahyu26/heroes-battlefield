import os
import time
import random

from battlefield.character import Character, Player
from battlefield.records import load_record, save_record, load_enemy

# menampilkan hp terkini
def showHP(player, enemy):
    # untuk tampilan burst skill cooldown
    if player.cd_burst == 0:
        cd_status = "Available"
    else:
        cd_status = f"{player.cd_burst}s"
    # untuk tampilan statistik
    print(f"\n{player.name}: {player.hp}/{player.max_hp} HP")
    print(f">> Potion [{player.potion}/3] | Burst CD: {cd_status}")
    print(f"{enemy.name}: {enemy.hp}/{enemy.max_hp} HP")
    

# fungsi untuk user action choice
def makeChoice() :
    while True:
        print("\nPilih Aksi:")
        print("1. Attack")
        print("2. Defend")
        print("3. Drink Potion (3x) +30 HP")
        print("4. Burst Skill (2x Damage)")
        choice = input("> ").strip()
        if choice in ["1", "2", "3", "4"]:
            return choice
        print("Input yang anda masukkan salah!")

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

    os.system('cls')
    print(f"\n{player.name} akan menghadapi {enemy.name}!")
    print("Pertandingan segera dimulai!")
    time.sleep(3)

    # Hitung mundur di bawah teks pertama
    for i in range(5, 0, -1):
        os.system('cls')
        print(f"\nMenghubungkan ke server dalam {i}...", end="\r")
        time.sleep(1)

    # Bersihkan layar setelah hitungan selesai
    os.system('cls')

    # selama hp player dan enemy lebih dari nol maka game berjalan
    while player.alive() and enemy.alive():
        os.system("cls")
        print("Arena Pertarungan")
        print("=================")

        record = load_record()
        print(f"Record: [{record['win']} win] | [{record['loss']} loss]")
        
        showHP(player, enemy)
        choice = makeChoice()

        # berdasarkan choice akan ada beberapa kondisi
        if choice == "1":
            damage = player.attack(enemy)
            print(f"\n[Player] {player.name} menyerang musuh dengan {damage} Damage")
            
        elif choice == "2":
            recover = player.defend()
            print(f"\n[Player] {player.name} bertahan memulihkan {recover} HP")

        elif choice == "3":
            # memanggil fungsi potion
            recover = player.drink_potion()
            # jika hp penuh tidak bisa pakai potion
            if recover == 0:
                print("\n[Player] HP masih penuh, silahkan coba aksi lainnya")
                time.sleep(2)
                continue
            # jika potion habis
            if recover == None:
                print("\n[Player] Potion Habis! Silahkan coba aksi lainnya!")
                time.sleep(2)
                continue
            # jika potion berhasil digunakan
            print(f"\n[Player] Menggunakan 1 potion dan memulihkan {recover} HP")

        elif choice == "4":
            # fitur burst dengan attack dan pengali 2 untuk burst skill
            burst = player.burst(enemy)
            # jika cooldown masih ada maka akan continue
            if burst is None:
                print(f"\n[Player] Burst Skill cooldown {player.cd_burst}s,\nsilahkan pilih aksi lain!")
                time.sleep(2)
                continue
            print(f"\n[Player] {player.name} menggunakan burst skill\ndan menghasilkan {burst} damage")

        # musuh akan terus menyerang selama hp nya lebih dari 0
        if enemy.alive():
            dmg = enemy.attack(player)
            print(f"\n[Enemy] {enemy.name} membalas serangan dengan {dmg} Damage")
        
        if player.cd_burst > 0:
            player.cd_burst -= 1

        time.sleep(3)
    
    # menang jika hp player lebih dari 0 dan hp enemy 0, kalah jika sebaliknya
    # menang atau kalah akan dimasukkan kedalam record
    if player.alive():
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