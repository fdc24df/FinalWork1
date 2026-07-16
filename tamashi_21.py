import random


class Card:
    RANK_VALUES = {
        "Jack": 10, "Queen": 10, "King": 10, "Ace": 11,
    }

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def value(self):
        return Card.RANK_VALUES.get(self.rank, None) or int(self.rank)

    def is_ace(self):
        return self.rank == "Ace"

    def __str__(self):
        return f"{self.rank} {self.suit}"


class Deck:
    SUITS = ["ყვავი", "ჯვარი", "გული", "აგური"]
    RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]

    def __init__(self):
        self.cards = [Card(rank, suit) for suit in Deck.SUITS for rank in Deck.RANKS]
        random.shuffle(self.cards)

    def draw(self):
        return self.cards.pop()


class Hand:
    def __init__(self):
        self.cards = []

    def add(self, card):
        self.cards.append(card)

    def total(self):
        return sum(c.value() for c in self.cards)

    def is_bust(self):
        return self.total() > 21

    def describe(self):
        return ", ".join(str(c) for c in self.cards)


def show_hand(owner_name, hand):
    print(f"{owner_name}-ის ხელში: {hand.describe()} | ჯამი: {hand.total()}")


def player_turn(deck, hand):
    while True:
        show_hand("შენს", hand)
        if hand.is_bust():
            print("ვაიმე, 21-ს გადააჭარბე!")
            return
        command = input("კიდევ ერთი კარტი გინდა? ('add' / 'stop'): ").strip().lower()
        if command == "add":
            hand.add(deck.draw())
        elif command == "stop":
            print("კარგი, ჩერდები.")
            return
        else:
            print("ვერ გავიგე ბრძანება — დაწერე 'add' ან 'stop'.")


def dealer_turn(deck, hand):
    while hand.total() < 17:
        hand.add(deck.draw())
    show_hand("დილერის", hand)


def announce_result(player_hand, dealer_hand):
    player_score = player_hand.total()
    dealer_score = dealer_hand.total()

    if player_score > 21:
        print("თქვენ წააგეთ")
        return
    if dealer_score > 21:
        print("თქვენ მოიგეთ")
        return
    if player_score > dealer_score:
        print("თქვენ მოიგეთ")
    elif player_score < dealer_score:
        print("თქვენ წააგეთ")
    else:
        print("ფრედი - თანაბარი ქულა")


class BlackjackGame:
    def __init__(self):
        self.deck = Deck()
        self.player_hand = Hand()
        self.dealer_hand = Hand()

    def deal_start(self):
        for _ in range(2):
            self.player_hand.add(self.deck.draw())
            self.dealer_hand.add(self.deck.draw())

    def run(self):
        print("=== ბლექჯეკი ===")
        self.deal_start()
        player_turn(self.deck, self.player_hand)
        if not self.player_hand.is_bust():
            dealer_turn(self.deck, self.dealer_hand)
        else:
            show_hand("დილერის", self.dealer_hand)
        announce_result(self.player_hand, self.dealer_hand)


def main():
    while True:
        game = BlackjackGame()
        game.run()
        again = input("\nერთხელ კიდევ ითამაშებ? (yes/no): ").strip().lower()
        if again != "yes":
            print("კარგად იყავი!")
            break


if __name__ == "__main__":
    main()
