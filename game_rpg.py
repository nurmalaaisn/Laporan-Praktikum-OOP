from abc import ABC, abstractmethod

# 1. ABSTRACT CLASS (Interface/Blueprint)
# Ini adalah KONTRAK untuk semua unit game
class GameUnit(ABC):
    """
    Abstract Base Class untuk semua unit dalam game.
    Semua class turunan WAJIB mengimplementasikan method di bawah ini.
    """

    @abstractmethod
    def serang(self, target):
        """Method untuk menyerang target"""
        pass

    @abstractmethod
    def info(self):
        """Method untuk menampilkan info unit"""
        pass

    @abstractmethod
    def diserang(self, damage):
        """Method untuk menerima damage"""
        pass

# 2. Implementasi pada Class Konkret
class Hero(GameUnit):
    # Constructor: Dijalankan saat Hero baru dibuat
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.__hp = hp
        self.attack_power = attack_power

    # GETTER: Cara resmi melihat HP
    def get_hp(self):
        return self.__hp

    # SETTER: Cara resmi mengubah HP (dengan validasi)
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0 # HP tidak boleh negatif
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    # Method untuk menampilkan info hero
    def info(self):
        print(f"Hero: {self.name} | HP: {self.get_hp()} | Power: {self.attack_power}")

    # Method menyerang: Objek ini (self) menyerang objek lain (lawan)
    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    # Method diserang: Menerima damage
    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.get_hp()}")

# Class Mage adalah anak dari class Hero
class Mage(Hero):
    def __init__(self, name, hp, attack_power, mana):
        # Memanggil constructor milik Parent (Hero)
        super().__init__(name, hp, attack_power)
        self.mana = mana

    def info(self):
        print(f"{self.name} [Mage] | HP: {self.get_hp()} | Mana: {self.mana}")

    # Mage punya skill khusus
    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2) # Damage 2x lipat
        else:
            print(f"{self.name} gagal skill! Mana tidak cukup.")

# ===== TAMBAHAN: CLASS ARCHER (POLYMORPHISM) =====
class Archer(Hero):
    def __init__(self, name, hp, attack_power, arrow_count):
        super().__init__(name, hp, attack_power)
        self.arrow_count = arrow_count

    def info(self):
        print(f"{self.name} [Archer] | HP: {self.get_hp()} | Arrows: {self.arrow_count}")

    # Override method serang dengan gaya Archer
    def serang(self, lawan):
        if self.arrow_count > 0:
            print(f"{self.name} (Archer) memanah {lawan.name} dari jauh! Jleb!")
            self.arrow_count -= 1
            lawan.diserang(self.attack_power)
        else:
            print(f"{self.name} kehabisan anak panah!")

# ===== TAMBAHAN: CLASS FIGHTER (POLYMORPHISM) =====
class Fighter(Hero):
    def __init__(self, name, hp, attack_power, armor):
        super().__init__(name, hp, attack_power)
        self.armor = armor

    def info(self):
        print(f"{self.name} [Fighter] | HP: {self.get_hp()} | Armor: {self.armor}")

    # Override method serang dengan gaya Fighter
    def serang(self, lawan):
        print(f"{self.name} (Fighter) memukul {lawan.name} dengan pedang! Slash!")
        lawan.diserang(self.attack_power)

    # Override method diserang dengan armor
    def diserang(self, damage):
        damage_setelah_armor = max(0, damage - self.armor)
        sisa_hp = self.get_hp() - damage_setelah_armor
        self.set_hp(sisa_hp)
        print(f"{self.name} terkena damage {damage} (blocked {self.armor}). Sisa HP: {self.get_hp()}")

# 4. CLASS MONSTER (Implementasi dari GameUnit)
class Monster(GameUnit):
    def __init__(self, jenis, hp, attack_power):
        self.name = jenis  # Pakai 'name' agar konsisten
        self.jenis = jenis
        self.__hp = hp
        self.attack_power = attack_power

    # GETTER
    def get_hp(self):
        return self.__hp

    # SETTER
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        else:
            self.__hp = nilai_baru

    # WAJIB: Implementasi method abstract
    def info(self):
        print(f"Monster: {self.jenis} | HP: {self.get_hp()} | Power: {self.attack_power}")

    # WAJIB: Implementasi method abstract (Versi Monster)
    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target.name}!")
        target.diserang(self.attack_power)

    # WAJIB: Implementasi method abstract
    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.jenis} terkena damage {damage}. Sisa HP: {self.get_hp()}")


# ==================== MAIN PROGRAM ====================

# -- Main Program --
# Membuat Object (Instansiasi)
hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)

print(f"HP awal hero1: {hero1.get_hp()}")
hero1.set_hp(500)
print(f"HP setelah diubah: {hero1.get_hp()}")

# Memanggil Method
hero1.info()
hero2.info()

# Tambah kode Output di akhir program
print("\n--- Pertarungan Dimulai ---")
hero1.serang(hero2) # Layla menyerang Zilong
hero2.serang(hero1) # Zilong membalas

# -- Main Program Baru --
print("\n--- Update Class Hero ---")
eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)

eudora.info()
eudora.serang(balmond) # Serangan biasa (warisan dari Hero)
eudora.skill_fireball(balmond) # Skill khusus Mage

# Test 3: Hero vs Monster
print("\n=== TEST 3: HERO VS MONSTER ===")
alucard = Hero("Alucard", 150, 25)
serigala = Monster("Serigala", 100, 15)

alucard.info()
serigala.info()

print("\n--- Pertarungan Hero vs Monster ---")
alucard.serang(serigala)
serigala.serang(alucard)

# Test 4: Monster vs Mage
print("\n=== TEST 4: MONSTER VS MAGE ===")
naga = Monster("Naga", 200, 30)
kagura = Mage("Kagura", 90, 35, 150)

naga.info()
kagura.info()

print("\n--- Monster menyerang Mage ---")
naga.serang(kagura)
kagura.skill_fireball(naga)

# Test 5: Coba buat GameUnit langsung (AKAN ERROR)
print("\n=== TEST 5: ABSTRACT CLASS ===")
try:
    unit = GameUnit()  #  ERROR!
except TypeError as e:
    print(f"Error: {e}")
    print("Terbukti: GameUnit tidak bisa diinstansiasi langsung!")


# ==================== DEMO SEDERHANA (TAMBAHAN) ====================
print("\n\n" + "="*60)
print("DEMO SEDERHANA: Contoh Abstraction dari Latihan")
print("="*60)

# Class sederhana untuk demo (BERBEDA dari Hero & Monster di atas)
class SimpleHero(GameUnit):
    def __init__(self, nama):
        self.nama = nama
        self.name = nama  # Agar kompatibel dengan diserang()

    def serang(self, target):
        print(f"Hero {self.nama} menebas {target}!")

    def info(self):
        print(f"Saya adalah Hero: {self.nama}")

    def diserang(self, damage):
        print(f"{self.nama} terkena serangan {damage} damage!")


class SimpleMonster(GameUnit):
    def __init__(self, jenis):
        self.jenis = jenis
        self.name = jenis  # Agar kompatibel dengan diserang()

    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target}!")

    def info(self):
        print(f"Saya adalah Monster: {self.jenis}")

    def diserang(self, damage):
        print(f"{self.jenis} terkena serangan {damage} damage!")


# Uji Coba Demo Sederhana
h = SimpleHero("Alucard")
m = SimpleMonster("Serigala")

h.info()
m.info()
h.serang("Goblin")
m.serang("Petani")


# ==================== DEMO POLYMORPHISM ====================
print("\n\n" + "="*60)
print("DEMO POLYMORPHISM: Satu Perintah, Banyak Respon")
print("="*60)

# Membuat pasukan campuran berbagai class
pasukan = [
    Mage("Eudora", 80, 30, 100),
    Archer("Miya", 90, 25, 50),
    Fighter("Zilong", 150, 35, 10),
    Mage("Gord", 75, 28, 120),
    Archer("Clint", 85, 27, 45)
]

print("--- INFO PASUKAN ---")
for pahlawan in pasukan:
    pahlawan.info()

print("\n--- PERANG DIMULAI ---")
# Target bersama: Monster Naga
target_monster = Monster("Naga Raksasa", 500, 40)
target_monster.info()
print()

# Satu loop, tapi setiap hero menyerang dengan cara berbeda (POLYMORPHISM!)
for pahlawan in pasukan:
    pahlawan.serang(target_monster)
    print()
