class Dealer:
    def __init__(self):
        self.cards = []
        self.sum = 0
        self.num_of_aces = 0

    def reset_hand(self):
        self.cards = []
        self.sum = 0
        self.num_of_aces = 0

    def get_card(self, card):
        if card.rank == "Ace":
            self.num_of_aces += 1
        self.cards.append(card)
        self.sum += card.value

    def show_first_card(self):
        if self.cards:
            return f"{self.cards[0]} (value = {self.cards[0].value})"
        return "No cards"
    def show_card(self,card):
        print(f"dealer drew: {card} (value = {card.value}) total = {self.sum}")

