

class Player:
     
     def __init__(self, name):
         self.name = name
         self.hand = []
     
     def place_card(self, index = 0):
         pass
     
     def take_card(self, card):
         pass

class Card:
    
    def __init__(self, rank):
        self.rank = rank

    def compare_to(self):
        pass

        
class Game:
    
    def __init__(self, players):
        self.players = players

   