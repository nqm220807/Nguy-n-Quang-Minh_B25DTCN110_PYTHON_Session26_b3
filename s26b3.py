from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, hp, atk):
        if hp <= 0:
            hp = 100
        if atk <= 0:
            atk = 100

        self.champion_id = champion_id
        self.name = name
        self.hp = hp
        self.atk = atk

    @abstractmethod
    def calculate_skill_damage(self):
        pass
    def get_combat_power(self):
        return self.hp + self.calculate_skill_damage()
    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        return self.get_combat_power() + other
    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, hp, atk, armor):
        super().__init__(champion_id, name, hp, atk)
        self.armor = armor
    def calculate_skill_damage(self):
        return self.atk * 2 + self.armor

class Mage(Champion):
    def __init__(self, champion_id, name, hp, atk, ap):
        super().__init__(champion_id, name, hp, atk)
        self.ap = ap
    def calculate_skill_damage(self):
        return self.atk * self.ap

champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2)
]

def find_champion(champion_id):
    for champ in champion_pool:
        if champ.champion_id == champion_id:
            return champ

    return None

def show_champions():
    print("\nDANH SÁCH TƯỚNG")
    for champ in champion_pool:
        if isinstance(champ, Warrior):
            print( champ.champion_id, champ.name, "Warrior", "Armor =", champ.armor, "Combat =", champ.get_combat_power())

        else:
            print(champ.champion_id,champ.name, "Mage", "AP =", champ.ap, "Combat =", champ.get_combat_power())

def add_champion():
    print("1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ: ")
    champion_id = input("Nhập mã: ")

    if find_champion(champion_id):
        print("Mã đã tồn tại!")
        return

    name = input("Nhập tên: ")
    hp = int(input("Nhập HP: "))
    atk = int(input("Nhập ATK: "))

    if choice == "1":
        armor = int(input("Nhập Armor: "))
        new_champ = Warrior( champion_id, name, hp, atk, armor)

    elif choice == "2":
        ap = float(input("Nhập AP: "))
        new_champ = Mage( champion_id, name, hp, atk, ap)

    else:
        print("Lựa chọn sai!")
        return

    champion_pool.append(new_champ)
    print("Thêm thành công!")


def compare_champions():
    id1 = input("Nhập mã thứ nhất: ")
    id2 = input("Nhập mã thứ hai: ")
    c1 = find_champion(id1)
    c2 = find_champion(id2)

    if c1 is None:
        print("Mã", id1, "không tồn tại")
        return
    if c2 is None:
        print("Mã", id2, "không tồn tại")
        return

    print(c1.name, "-", c1.get_combat_power())
    print(c2.name, "-", c2.get_combat_power())

    if c1 > c2:
        print(c1.name, "mạnh hơn")
    else:
        print(c2.name, "mạnh hơn")

def team_power():
    ids = input("Nhập danh sách mã (cách nhau dấu phẩy): ")

    ids = ids.split(",")
    total = 0

    for champion_id in ids:
        champion_id = champion_id.strip()
        champ = find_champion(champion_id)

        if champ is None:
            print(f"Mã tướng {champion_id} không hợp lệ, bỏ qua!")
            continue

        print( champ.champion_id, champ.name, champ.get_combat_power())
        total = champ + total

    print("Tổng chiến lực:", total)

while True:
    print("""
===== MENU =====
1. Xem tướng
2. Thêm tướng
3. So sánh tướng
4. Tính chiến lực đội hình")
5. Thoát
""")

    choice = input("Chọn: ")

    if choice == "1":
        show_champions()

    elif choice == "2":
        add_champion()

    elif choice == "3":
        compare_champions()

    elif choice == "4":
        team_power()

    elif choice == "5":
        print("Da thoat chuong trinh")
        break

    else:
        print("Chọn sai!")