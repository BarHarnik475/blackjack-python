from deck import Deck
from player import Player
from dealer import Dealer


class Game:
    def __init__(self, player_name="Bar"):
        self.deck = Deck()
        self.deck.shuffle()
        self.player = Player(player_name)
        self.dealer = Dealer()
        self.bet_amount = 0

    def start_new_round(self):
        self.player.reset_hand()
        self.dealer.reset_hand()
        self.bet_amount = 0

    def deal_initial_cards(self):
        for _ in range(2):
            self.player.get_card(self.deck.deal_card())
            self.dealer.get_card(self.deck.deal_card())

    def ask_for_bet(self):
        while True:
            raw_input = input(f"{self.player.name} please place your bet: ")
            if not raw_input.isdigit():
                print("wrong input please enter a number ")
                continue
            amount = int(raw_input)
            if self.player.bet(amount):
                self.bet_amount = amount
                return

    def check_for_aces(self,flag):
        if(flag == 0):
            if self.player.num_of_aces > 0:
                self.player.sum -= 9
                self.player.num_of_aces -= 1
                print(f"player chose to use the card Ace an a value two. new player sum is: {self.player.sum}")
                return True
            else:
                return False
        elif(flag == 1):
            if self.dealer.num_of_aces > 0:
                self.dealer.sum -= 9
                self.dealer.num_of_aces -= 1
                print(f"dealer chose to use the card Ace as value two. new dealer sum is: {self.dealer.sum}")
                return True
            else:
                return False

    def player_turn(self):
        while True:
            move = input("player please make your move hit or stay: ").upper()
            if move == "HIT":
                self.player.get_card(self.deck.deal_card())
                print(self.player)
                if self.player.sum == 21:
                    return "PLAYER_BLACKJACK"
                if self.player.sum > 21:
                    if self.check_for_aces(0):
                        continue
                    else:
                        return "PLAYER_BUST"
            elif move == "STAY":
                return "PLAYER_STAY"
            else:
                print("wrong input please try again")



    def dealer_turn(self):
        print("Dealer turn")
        if len(self.dealer.cards) == 2:
            print(f"dealer second card is {self.dealer.cards[1]} (value = {self.dealer.cards[1].value})")    
        while True:
            if self.dealer.sum > 21:
                if self.check_for_aces(1):
                    continue
                else:
                    print(f"Dealer busts with {self.dealer.sum}")
                    return "DEALER_BUST"
            if self.dealer.sum > self.player.sum or self.dealer.sum == 21:
                return "DEALER_WINS"
            card = self.deck.deal_card()
            self.dealer.get_card(card)
            self.dealer.show_card(card)

    def resolve_round(self, result):
        if result in ("PLAYER_BLACKJACK", "DEALER_BUST"):
            print(f"{self.player.name} won the bet")
            self.player.add(self.bet_amount * 2)
        elif result in ("PLAYER_BUST", "DEALER_WINS"):
            print(f"dealer total sum is: {self.dealer.sum}, the house always wins!")

    def play(self):
        print("Welcome to Blackjack!")
        while True:
            if self.player.money == 0:
                print(f"{self.player.name} lost all his money. Get out of the casino!")
                break

            self.start_new_round()
            self.ask_for_bet()
            self.deal_initial_cards()

            print(self.player)
            print("Dealer shows:", self.dealer.show_first_card())

            player_result = self.player_turn()

            if player_result == "PLAYER_BUST":
                self.resolve_round("PLAYER_BUST")

            elif player_result == "PLAYER_BLACKJACK":
                self.resolve_round("PLAYER_BLACKJACK")

            elif player_result == "PLAYER_STAY":
                dealer_result = self.dealer_turn()
                self.resolve_round(dealer_result)


            cont = input("do you want to keep playing? reply with yes or no: ").upper()
            if cont == "NO":
                break
    

    
        
    





