import random

class characters:
    def __init__(self):
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()
        self.hitpoints = 10 + self.modifier(self.constitution)

    def ability(self):
        dice =  sorted(random.randint(1,7) for _ in range(4))
        return sum(dice[1:])
    
    def modifier(self,ability):
        return (ability - 10) // 2
    
karakter = characters()

print(f"strength: {karakter.strength}")
print(f"Dexterity: {karakter.dexterity}")
print(f"Constitution: {karakter.constitution}")
print(f"Intelligence: {karakter.intelligence}")
print(f"Wisdom: {karakter.wisdom}")
print(f"Charisma: {karakter.charisma}")
print(f"hitpoints: {karakter.hitpoints}")