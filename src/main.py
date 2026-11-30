import os
import time
import random

# variasi musuh dan kemampuannya
MONSTERS = [
    {"name":"Guard","hp":80,"min_damage":4,"max_damage":13},
    {"name":"Spectator","hp":95,"min_damage":7,"max_damage":15},
    {"name":"Commander","hp":110,"min_damage":9,"max_damage":17},
]

# durasi cooldown untuk burst skill
COOLDOWN_BURST = 3

# membuat class karakter
class Character:

    def __init__(self, name, hp, min_damage, max_damage, potion=0):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.potion = potion
        self.cd_burst = 0
    
    def alive(self):
        return self.hp > 0
    
    # fungsi untuk fitur serangan dan memberikan damage secara acak
    def attack(self, target, pengali=1):
        damage = random.randint(self.min_damage, self.max_damage)
        damage = int(damage * pengali)
        target.hp = max(0, target.hp - damage)
        return damage
    
    # fungsi untuk fitur bertahan dan memulihkan HP secara acak
    def defend(self):
        recover = random.randint(9, 12)
        new_hp = min(self.max_hp, self.hp + recover)
        selisih = new_hp - self.hp
        self.hp = new_hp
        return selisih

    # fungsi untuk fitur potion, ada batasnya dan memulihkan 30 HP
    def drink_potion(self):
        if self.potion <= 0:
            return None
        self.potion -= 1
        new_hp = min(self.max_hp, self.hp + 30)
        selisih = new_hp - self.hp
        self.hp = new_hp
        return selisih

    # menampilkan hp terkini
    def showHP(self, enemy):
        # untuk tampilan burst skill cooldown
        if self.cd_burst == 0:
            cd_status = "Available"
        else:
            cd_status = f"{self.cd_burst}s"
        # untuk tampilan statistik
        print(f"\n{self.name}: {self.hp}/{self.max_hp} HP")
        print(f">> Potion [{self.potion}/3] | Burst CD: {cd_status}")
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
    player = Character(username, hp=100, min_damage=8, max_damage=18, potion=3)
    # mengacak data enemy dari list
    enemy_list = random.choice(MONSTERS)
    enemy = Character(
        enemy_list['name'], 
        enemy_list['hp'], 
        enemy_list['min_damage'], 
        enemy_list['max_damage'],
        )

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
        
        player.showHP(enemy)
        choice = makeChoice()

        # berdasarkan choice akan ada beberapa kondisi
        if choice == "1":
            damage = player.attack(enemy)
            print(f"\n[Player] {player.name} menyerang musuh dengan {damage} Damage")
        elif choice == "2":
            recover = player.defend()
            print(f"\n[Player] {player.name} bertahan memulihkan {recover} HP")
        elif choice == "3":
            # jika hp penuh tidak bisa pakai potion
            if player.hp == player.max_hp:
                print("\n[Player] HP masih penuh, silahkan coba aksi lainnya")
                time.sleep(2)
                continue
            # jika potion lebih dari nol
            if player.potion > 0:
                # jika hp lebih dari 70 akan ada warning terkait penggunaan potion
                if player.hp > 70:
                    potion_potencial = player.max_hp - player.hp
                    print("\n[Warning]")
                    print(f"Hanya akan memulihkan {potion_potencial}/30 HP")
                    # opsi untuk melanjutkan atau berhenti menggunakan potion
                    potion_decision = input("Ingin pakai potion [y/n]: ")
                    if potion_decision != "y":
                        print("\nPenggunaan potion dibatalkan!")
                        time.sleep(2)
                        continue
            # memanggil fungsi potion
            recover = player.drink_potion()
            # jika potion habis
            if recover == None:
                print("\n[Player] Potion Habis! Silahkan coba aksi lainnya!")
                time.sleep(2)
                continue
            # jika potion berhasil digunakan
            print(f"\n[Player] Menggunakan 1 potion dan memulihkan {recover} HP")
        elif choice == "4":
            # jika cooldown masih ada maka akan continue
            if player.cd_burst > 0:
                print(f"\n[Player] Burst Skill cooldown {player.cd_burst}s,\nsilahkan pilih aksi lain!")
                time.sleep(2)
                continue
            # fitur attack dengan pengali 2 untuk burst skill
            burst = player.attack(enemy, 2)
            player.cd_burst = COOLDOWN_BURST
            print(f"\n[Player] {player.name} menggunakan burst skill\ndan menghasilkan {burst} damage")

        # musuh akan terus menyerang selama hp nya lebih dari 0
        if enemy.hp > 0:
            dmg = enemy.attack(player)
            print(f"\n[Enemy] {enemy.name} membalas serangan dengan {dmg} Damage")
        
        # disetiap loop, durasi cooldown akan berkurang
        if player.cd_burst > 0:
            player.cd_burst -= 1

        time.sleep(3)
    
    # menang jika hp player lebih dari 0 dan hp enemy 0, kalah jika sebaliknya
    if player.alive():
        print(f"\nGAME WIN!\n{player.name} berhasil menang!") 
    else:
        print(f"\nGAME OVER!\n{player.name} dikalahkan dan {enemy.name} menang!")

if __name__ == "__main__":
    main()