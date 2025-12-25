class Player:
    def __init__(self,name):
        self.name = name
        self.money = 100
        self.cards = []
        self.sum = 0
        self.num_of_aces = 0
    
    def bet(self,amount):
        if(self.money - amount < 0):
            print(f'Sorry {self.name} has only {self.money} please place a lower bet')
            return 0
        else:
            self.money = self.money - amount
            return 1
    def add(self,amount):
        self.money = self.money + amount
    
    def reset_hand(self):
        self.cards = []
        self.sum = 0
        self.num_of_aces = 0

    def get_card(self,card):
        if card.rank == "Ace":
            self.num_of_aces += 1
        self.cards.append(card)
        self.sum = self.sum + card.value
    def __str__(self):
        cards_str = ""
        for card in self.cards:
            cards_str += str(card) + " "
        return self.name + ": " + cards_str + "(Total = " + str(self.sum) + ")"