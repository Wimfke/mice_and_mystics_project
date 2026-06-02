from game.character import Character


class Minion(Character):
    def __init__(self, name, max_health, attack, defense, abilities, is_ranged, is_large):
        super().__init__(name, max_health, attack, defense)
        self.abilities = abilities
        self.is_ranged = is_ranged
        self.is_large = is_large
    
    def is_defeated(self):
        return self.health <= 0

roaches = Minion("Roaches", 1, 2, 1, ["steal"], False, False)
rat_warriors = Minion("Rat Warriors", 1, 2, 2, ["aggressive"], False, False)
elite_rat_warriors = Minion("Elite Rat Warriors", 1, 2, 2, ["aggressive"], True, False)
captain_vurst = Minion("Captain Vurst", 3, 3, 3, ["pistoleer"], True, False)
skitter_clak = Minion("Skitter-Clak", 3, 2, 2, ["constrict", "carapace"], False, True)
cave_centipede = Minion("Cave Centipede", 4, 3, 2, ["stun"], False, True)
spider = Minion("Spider", 3, 2, 3, ["poison"], False, True)
vanestras_sting = Minion("Vanestra's Sting", 1, 4, 4, ["poison"], False, True)
vanestras_call = Minion("Vanestra's Call", 1, 4, 4, ["summon"], False, True)
vanestras_web = Minion("Vanestra's Web", 1, 3, 4, ["entangle"], True, True)
vanestras_charm = Minion("Vanestra's Charm", 1, 3, 4, ["charm"], True, True)
brodie_chases = Minion("Brodie Chases", 1, 3, 4, ["chases"], False, True)
brodie_pounces = Minion("Brodie Pounces", 1, 3, 4, ["pounces"], False, True)