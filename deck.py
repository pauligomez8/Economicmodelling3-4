import random
class PlayingCard:
    SUITS = ["♥","♦", "♣", "♠" ]
    RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    def __init__(self, suit, rank):
        #check if suit and rank are ok
        if suit not in self.SUITS:
            raise ValueError("Suit must be in {self.SUITS}")
        if rank not in self.RANKS:
            raise ValueError("Rank must be in {self.RANKS}")
        self._suit = suit
        self._rank = rank

    def __str__(self):
        return f"{self._suit}{self._rank}" #so I can print the card
    def __repr__(self):
        return self.__str__()

    @property
    def suit(self): #getter, no setter
        return self._suit

    @property
    def rank(self):
        return self._rank

class Deck:
    def __init__(self):
        self._cards = []
        for suit in PlayingCard.SUITS:
            for rank in PlayingCard.RANKS:
                self._cards.append(PlayingCard(suit, rank))

    @property
    def cards(self):
        return self._cards[:] #makes our deck unappendable by the cheater now, they can append the copy but not the real deck
    def __str__(self):
        return str(self.cards)

    def shuffle(self):
        random.shuffle(self._cards)

    def deal(self):
        return self._cards.pop(0)

def __len__(self):
        return len(self._cards)

if __name__  == ("__main__"):
    card = PlayingCard("♦", "7")
    print(card)
    #card._rank = "A" # cheater, we dont like cheaters
    #print(card)
    deck = Deck()
    deck.shuffle()
    print(deck._cards)
    card = deck.deal() #dealing the card
    print(card) #printing the card
    print(deck) #printing the remaining deck
    #deck.cards.append(card) #cheater found another loophole
    #print(deck)