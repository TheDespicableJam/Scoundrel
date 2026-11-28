import random

ranks = {
    11:"Jack",
    12:"Queen",
    13:"King",
    14:"Ace" ,
}

suits = {
    "Spades": 15,
    "Clubs": 15,
    "Hearts": 11,
    "Diamonds": 11
}

class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
    def __repr__(self):
        return f"{ranks.get(self.rank, self.rank)} of {self.suit}"

def build_deck():
    deck = []
    for suit in suits:
        for i in range(2, suits[suit]):
            card = Card(i, suit)
            deck.append(card)
    return deck

current_deck = build_deck()

#Tests while making
if __name__ == "__main__":

    random.shuffle(current_deck)

    print(current_deck)
