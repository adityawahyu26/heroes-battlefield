import os
import time
from battlefield.records import load_record
from battlefield.show import showHP, makeChoice

def run_game(player, enemy):
    """Menjalankan pertarungan sampai salah satu kalah.
    Mengembalikan True kalau player menang."""
    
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

    return player.alive()