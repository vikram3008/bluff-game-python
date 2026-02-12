import random
from parameters import *


def resolve_bluff(pile, liar_hand, caller_hand, card_lie, card_play):
    print(f"\nClaimed: {card_lie}")
    print(f"Actually played: {card_play}")

    # Who picks the pile?
    if card_lie.card_no() == card_play.card_no():
        print("❌ No bluff! Caller picks up the pile.\n")
        picker = caller_hand
    else:
        print("✅ Bluff caught! Liar picks up the pile.\n")
        picker = liar_hand

    # Move entire pile to picker
    temp_cards = []
    while pile.cards:
        temp_cards.append(pile.pop_card())

    # Give cards to picker
    for c in temp_cards:
        picker.add_card(c)

    # ⭐ VERY IMPORTANT: restart pile using ONE of those cards
    restart_card = temp_cards[-1]
    pile.add_card(restart_card)
    picker.remove_card(restart_card)

    print("New card placed on table to continue:", restart_card)


def user_call_bluff():
    choice = input("Call bluff? (y/n): ").lower()
    return choice == 'y'


def show_hand(hand):
    print("\nYour cards:")
    for i, card in enumerate(hand.cards):
        print(f"{i}: {card}")


def main():
    print("🎴 WELCOME TO BLUFF GAME 🎴\n")

    deck = Deck()
    deck.shuffle()

    human = Hand("You")
    computer = Hand("Computer")
    pile = Deck()
    pile.cards = []

    deck.move_cards(human, 10)
    deck.move_cards(computer, 10)

    # first card on table
    first_card = deck.pop_card()
    pile.add_card(first_card)
    print("Starting card on table:", first_card)

    while human.cards and computer.cards:

        # ---------------- COMPUTER TURN ----------------
        print("\n===== COMPUTER TURN =====")

        last_card = pile.last_card()
        possible = next_cards(last_card)
        correct = right_cards(computer.cards, possible)

        if correct:
            card_play = random.choice(correct)
            card_lie = card_play
            print("Computer plays a card.")
        else:
            card_lie, card_play = bluff_card(computer.cards, possible)
            print("Computer plays a card (maybe bluff).")

        computer.move_card(pile, card_play)

        if user_call_bluff():
            resolve_bluff(pile, computer, human, card_lie, card_play)

        if not computer.cards:
            break

        # ---------------- HUMAN TURN ----------------
        print("\n===== YOUR TURN =====")
        show_hand(human)

        idx = int(input("Select card index to play: "))
        card_play = human.cards[idx]

        possible = next_cards(pile.last_card())
        print("Valid next cards should be:")
        for c in possible:
            print("-", c)

        lie = input("Do you want to lie? (y/n): ").lower() == 'y'
        if lie:
            card_lie = random.choice(possible)
        else:
            card_lie = card_play

        human.move_card(pile, card_play)

        if call_bluff():
            print("Computer calls BLUFF!")
            resolve_bluff(pile, human, computer, card_lie, card_play)

    # ---------------- WINNER ----------------
    if not human.cards:
        print("\n🏆 YOU WIN!")
    else:
        print("\n💀 COMPUTER WINS!")


if __name__ == "__main__":
    main()
