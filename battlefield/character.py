"""Model karakter: Karakter (kelas dasar) dan Pemain."""
import random

# membuat class karakter
class Character:
    def __init__(self, name, hp, min_damage, max_damage):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.min_damage = min_damage
        self.max_damage = max_damage
    
    # fungsi untuk mengecek hp karakter
    def alive(self):
        return self.hp > 0
    
    # fungsi untuk fitur serangan dan memberikan damage secara acak
    def attack(self, target, pengali=1):
        damage = random.randint(self.min_damage, self.max_damage)
        damage = int(damage * pengali)
        target.hp = max(0, target.hp - damage)
        return damage
    
    # fungsi untuk fitur bertahan dan memulihkan HP secara acak
    def recover(self, hp_recover):
        new_hp = min(self.max_hp, self.hp + hp_recover)
        selisih = new_hp - self.hp
        self.hp = new_hp
        return selisih

# membuat class untuk player 
class Player(Character):
    def __init__(self, name, hp, min_damage, max_damage, potion=0):
        super().__init__(name, hp, min_damage, max_damage)
        self.potion = potion
        self.cd_burst = 0
    
    def defend(self):
        return self.recover(random.randint(9, 12))
    
    # fungsi untuk fitur potion, ada batasnya dan memulihkan 30 HP
    def drink_potion(self):
        if self.hp != self.max_hp:
            if self.potion <= 0:
                return None
            self.potion -= 1
            return self.recover(30)
        return 0
    
    # fungsi untuk menggunakan burst skill 
    def burst(self, target):
        if self.cd_burst > 0:
            return None
        self.cd_burst = 3
        return self.attack(target, 2)