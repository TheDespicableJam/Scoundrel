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
        self.last_skip = False
        self.last_potion = False
        self.discard = []
        random.shuffle(self.deck)
    def deal_room(self):
        while len(self.room) < 4 and len(self.deck) != 0:
            self.room.append(self.deck.pop(0))
        return self.room

#Tests while making
if __name__ == "__main__":
    new_game = Game(20)
    print(new_game.deal_room())
    new_game.room.pop(0)
    new_game.room.pop(0)
    new_game.room.pop(0)
    print(new_game.deal_room())
    new_game.room.pop(0)
    new_game.room.pop(0)
    new_game.room.pop(0)
    new_game.deck = new_game.deck[:2]
    print(new_game.deal_room())
    print(new_game.deck)
