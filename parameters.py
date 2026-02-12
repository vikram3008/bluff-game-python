import random


def abstract_card_suit_rank(card_no: str) -> tuple:
    suit = int(card_no[0])
    rank = int(card_no[1:])
    return (suit, rank)


class Card:
    suit_names = ["None", "Clubs", "Diamond", "Hearts", "Spades"]
    rank_names = ["None", "Ace", 2, 3, 4, 5, 6, 7, 8, 9, 10, "Jack", "Queen", "King"]

    def __init__(self, suit=1, rank=2) -> None:
        self.rank = int(rank)
        self.suit = int(suit)

    def __str__(self) -> str:
        return f"{Card.rank_names[self.rank]} of {Card.suit_names[self.suit]}"

    def card_no(self) -> str:
        return str(self.suit) + str(self.rank)

    def __lt__(self, other) -> bool:
        if self.suit != other.suit:
            return self.suit < other.suit
        return self.rank < other.rank


class Deck:
    def __init__(self) -> None:
        self.cards = []
        for suit in range(1, 5):
            for rank in range(1, 14):
                self.cards.append(Card(suit, rank))

    def pop_card(self, i=-1):
        return self.cards.pop(i)

    def remove_card(self, card):
        self.cards.remove(card)

    def insert_card_at_beginning(self, card):
        self.cards.insert(0, card)

    def add_card(self, card):
        self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def last_card(self):
        return self.cards[-1] if self.cards else None

    def move_cards(self, other, num):
        for _ in range(num):
            other.add_card(self.pop_card())

    def move_card(self, other, card):
        self.remove_card(card)
        other.insert_card_at_beginning(card)


class Hand(Deck):
    def __init__(self, label_name) -> None:
        self.cards = []
        self.label = label_name


def next_cards(last_card: Card) -> list:
    last_suit, last_rank = abstract_card_suit_rank(last_card.card_no())
    possible_cards = []

    next_rank = last_rank + 1 if last_rank < 13 else 1
    possible_cards.append(Card(last_suit, next_rank))

    for suit in range(1, 5):
        if suit != last_suit:
            possible_cards.append(Card(suit, last_rank))

    return possible_cards


def right_cards(cards_in_hand: list, possible_cards: list) -> list:
    correct = []
    for c in cards_in_hand:
        for p in possible_cards:
            if c.card_no() == p.card_no():
                correct.append(c)
    return correct


def bluff_card(cards_in_hand: list, possible_cards: list):
    card_lie = random.choice(possible_cards)
    card_play = random.choice(cards_in_hand)
    return (card_lie, card_play)


def call_bluff():
    return random.choice([True, False])