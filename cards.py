ranks = {
    11:"Jack",
    12:"Queen",
    13:"King",
    14:"Ace" ,
}

class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
    def __str__(self):
        return f"{ranks.get(self.rank, self.rank)} of {self.suit}"

card1 = Card(3, "Diamond")
card2 = Card("King", "Hearts")

print(f"first card: {card1}\nSecond card: {card2}")