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
    def deal_room(self):
        if not self.room:
            for i in range(4):
                self.room.append(self.deck.pop(0))
        return self.room

if __name__ == "__main__":
    new_game = Game(20)
    print(new_game.health, new_game.max_hp)
    print(len(new_game.deck))
    print(new_game.deck[0], new_game.deck[1],new_game.deck[2],new_game.deck[3])
    print(new_game.room)
    print(new_game.deal_room())
    print(len(new_game.deck))

