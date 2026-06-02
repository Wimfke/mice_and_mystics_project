class Character:
    def __init__(self, name, max_health, attack, defense):
        self.name = name
        self.max_health = max_health
        self.health = max_health
        self.attack = attack
        self.defense = defense
    
    def take_damage(self, amount):
        self.health = max(0, self.health - amount)

     def __repr__(self):
        return f"Hero({self.name} | HP: {self.health}/{self.max_health} | ATK: {self.attack} | DEF: {self.defend})"