import json

class Players:
    def __init__(self, id, cards=[], rps="", cumulative_val=0):
        """defines attributes for the Player class

        Args:
            id (int): player identification number
            cards (list of card objects): cards the player is currently holding
            rps (str): "hand" signal a player is throwing for rock-paper-scissors
            cumulative_val (int): cumulative value points of cards player is holding
        """
        self.id = 0
        self.cards = cards
        self.rps = rps
        self.cumulative_val = cumulative_val

class Card:
    def __init__(self, card_name, suit, value_points=0, holder=None):
        """defines attributes for the Card class

        Args:
            holder (str): player holding the card
            card_name (str): name of the card (e.g Queen of Hearts)
            suit (str)): suit of card
            value_points (int): numerical value of the card
        """
        self.holder = holder
        self.card_name = card_name
        self.suit = suit
        self.value_points = value_points
        
class Game:
    """_summary_
    """
    def __init__(self, players):
        self.players = []
        self.deck = []
    
    def import_deck(self, filepath):
        """Reads a JSON file of cards and returns a list of Cards objects.

         Args:
            filepath (str): path to the JSON file

        Returns:
            list[Cards]: one Card object per entry in the file
        """
        with open(filepath, "r", encoding="utf-8") as f:
            card_info = json.load(f)
        deck = []
        for card in card_info:
            if card["suit"] == "joker":
                name = f"{card['color'].title()} Joker"
                suit = "joker"
            else:
                rank = card["rank"]
                suit = card["suit"]
                name = f"{rank} of {suit.title()}"
            deck.append(Card(name, suit, card["value"]))
        return deck
        
    def deal(self, deck):
        pass
    
    def play_rps(self, player1, player2):
        pass
        
    def eliminate_player(self):
        pass

    def next_player(self):
        pass
        
    def next_round(self):
            self.current_round += 1
            self.current_player = 0
            self.current_turn = 0
        
