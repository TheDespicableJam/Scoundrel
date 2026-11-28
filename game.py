import random
from cards import build_deck
class Game:
    def __init__(self, max_hp):
        self.deck = build_deck()
        self.max_hp = max_hp
        self.health = max_hp
        self.room = []
        self.weapon = None
        self.durability = None
        self.last_skip = None
        self.last_potion = None
        self.discard = []
        random.shuffle(self.deck)

def deal_room():
    if not new_game.room:
        for i in range(4):
            new_game.room.append(new_game.deck[i])

if __name__ == "__main__":
    new_game = Game(20)
    print(new_game.health, new_game.max_hp)
    print(len(new_game.deck))
    print(new_game.deck[0])
    print(new_game.room)
    deal_room()
    print(new_game.room)

