class Hero:
    def __init__(self, name, max_health, attack_dice, defense_dice, lore, move, roles=None):
        self.name = name
        self.max_health = max_health
        self.health = max_health
        self.move = move
        self.attack = attack_dice
        self.defend = defense_dice
        self.lore = lore
        self.roles = roles if roles is not None else []
        self.cheese = 0

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)
            
    def heal(self, amount):
        self.health = min(self.max_health, self.health + amount)
        
    def is_alive(self):
        return self.health > 0
        
    def __repr__(self):
        return f"Hero({self.name} | HP: {self.health}/{self.max_health} | Move: {self.move} | ATK: {self.attack} | DEF: {self.defend} | Cheese: {self.cheese})"
    
Collin = Hero("Collin", 3, 2, 1, 2, 2, ["leader", "warrior"])
Nez = Hero("Nez", 3, 2, 1, 2, 1, ["tinkerer", "warrior"])
Filch = Hero("Filch", 3, 2, 2, 1, 3, ["scamp"])
Maginos = Hero("Maginos", 3, 1, 1, 3, 2, ["mystic"])
Tilda = Hero("Tilda", 3, 2, 1, 2, 2, ["healer"])
Lily = Hero("Lily", 3, 2, 2, 1, 2, ["archer"])