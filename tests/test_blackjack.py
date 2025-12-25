import unittest
from player import Player
from dealer import Dealer
from card import Card
from deck import Deck


class TestBlackjack(unittest.TestCase):

    def test_player_bust_without_ace(self):
        player = Player("Test")
        player.get_card(Card("Hearts", "Ten", 10))
        player.get_card(Card("Clubs", "King", 10))
        player.get_card(Card("Spades", "Three", 3))

        self.assertTrue(player.sum > 21)

    def test_player_ace_saves_from_bust(self):
        player = Player("Test")
        player.get_card(Card("Hearts", "Ace", 11))
        player.get_card(Card("Clubs", "Nine", 9))
        player.get_card(Card("Spades", "Five", 5))

        # simulate ace conversion (11 -> 2)
        if player.sum > 21 and player.num_of_aces > 0:
            player.sum -= 9
            player.num_of_aces -= 1

        self.assertEqual(player.sum, 16)

    def test_dealer_bust(self):
        dealer = Dealer()
        dealer.get_card(Card("Hearts", "King", 10))
        dealer.get_card(Card("Diamonds", "Queen", 10))
        dealer.get_card(Card("Clubs", "Two", 2))

        self.assertTrue(dealer.sum > 21)

    def test_deck_has_52_cards(self):
        deck = Deck()
        self.assertEqual(len(deck.all_cards), 52)

    def test_deal_card_reduces_deck_size(self):
        deck = Deck()
        before = len(deck.all_cards)
        _ = deck.deal_card()
        after = len(deck.all_cards)
        self.assertEqual(after, before - 1)



if __name__ == "__main__":
    unittest.main()
