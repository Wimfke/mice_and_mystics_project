from game.character import Character


class Hero(Character):
    def __init__(self, name, max_health, attack, defense, lore, move, roles, abilities, equipment):
        super().__init__(name, max_health, attack, defense)
        self.move = move
        self.lore = lore
        self.roles = roles
        self.abilities = abilities
        self.equipment = equipment
        self.cheese = 0
        self.status_effects = set()
            
    def heal(self, amount):
        self.health = min(self.max_health, self.health + amount)
        
    def is_captured(self):
        return self.health <= 0
    
    def add_status(self, status):
        self.status_effects.add(status)

    def remove_status(self, status):
        self.status_effects.discard(status)
        
    def __repr__(self):
        return f"Hero({self.name} | HP: {self.health}/{self.max_health} | Move: {self.move} | ATK: {self.attack} | DEF: {self.defense} | Cheese: {self.cheese})"


collin = Hero("Collin", 3, 2, 1, 2, 2, ["leader", "warrior"], ["born_to_lead"], ["collin's_sword", "leather_breastplate"])
nez = Hero("Nez", 4, 2, 1, 2, 1, ["tinkerer", "warrior"], ["fierce_resistance"], ["nez's_hammer"])
filch = Hero("Filch", 3, 2, 2, 1, 3, ["scamp"], ["pilfer", "prehensile_tail"], ["dagger"])
maginos = Hero("Maginos", 3, 1, 1, 3, 2, ["mystic"], ["draw_power"], ["maginos'_staff"])
tilda = Hero("Tilda", 3, 2, 1, 2, 2, ["healer"], ["draw_empathetic_power"], ["tilda's_mace", "leather_breastplate"])
lily = Hero("Lily", 3, 2, 2, 1, 2, ["archer"], ["lessons_learned", "explorer"], ["lily's_bow"])