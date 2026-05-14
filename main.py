class FantasyNameGenerator:
    def __init__(self):
        self.first_names = ["Astrid", "Eira", "Lila", "Piper", "Remi", "Sage", "Wren", "Clio", "Luna", "Aria"]
        self.last_names = ["Blackwood", "Moonwhisper", "Stardust", "Nightshade", "Emberfell", "Windrunner", "Forestheart", "Ravenwood", "Mistdancer", "Dawnbreaker"]
        self.suffixes = ["the Brave", "the Wise", "the Fearless", "the Powerful", "the Mysterious", "the Enchanted", "the Legendary", "the Unyielding", "the Unconquerable", "the Invincible"]
        self.prefixes = ["Lady", "Lord", "Sir", "Dame", "King", "Queen", "Prince", "Princess", "Baron", "Baroness"]

    def generate_name(self):
        import random
        first_name = random.choice(self.first_names)
        last_name = random.choice(self.last_names)
        suffix = random.choice(self.suffixes)
        prefix = random.choice(self.prefixes)
        name = f"{prefix} {first_name} {last_name} {suffix}"
        return name

    def generate_full_name(self):
        import random
        first_name = random.choice(self.first_names)
        last_name = random.choice(self.last_names)
        suffix = random.choice(self.suffixes)
        prefix = random.choice(self.prefixes)
        full_name = f"{prefix} {first_name} {last_name} {suffix}"
        return full_name

    def generate_simple_name(self):
        import random
        first_name = random.choice(self.first_names)
        last_name = random.choice(self.last_names)
        simple_name = f"{first_name} {last_name}"
        return simple_name

generator = FantasyNameGenerator()
print(generator.generate_name())
print(generator.generate_full_name())
print(generator.generate_simple_name())

class Character:
    def __init__(self, name, age, occupation):
        self.name = name
        self.age = age
        self.occupation = occupation

    def introduce(self):
        print(f"Hello, my name is {self.name} and I am a {self.age} year old {self.occupation}.")

class Warrior(Character):
    def __init__(self, name, age, occupation, weapon):
        super().__init__(name, age, occupation)
        self.weapon = weapon

    def introduce(self):
        super().introduce()
        print(f"I wield a mighty {self.weapon} and am ready for battle.")

class Mage(Character):
    def __init__(self, name, age, occupation, spell):
        super().__init__(name, age, occupation)
        self.spell = spell

    def introduce(self):
        super().introduce()
        print(f"I can cast the powerful {self.spell} spell.")

warrior = Warrior("Astrid Blackwood the Brave", 25, "Warrior", "Sword")
warrior.introduce()

mage = Mage("Eira Moonwhisper the Wise", 30, "Mage", "Fireball")
mage.introduce()