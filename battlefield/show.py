# module yang menyimpan status hp player dan fungsi untuk meminta choice player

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