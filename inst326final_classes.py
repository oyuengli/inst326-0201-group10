import json, random

class Player:
    """Represents a player and all the cards they hold, performs hand operations
    as well as all the player choices.
    """
    
    def __init__(self, id, cards=None, rps="", cumulative_val=0):
        """Defines attributes for the Player class.

        Args:
            id (int): player identification number
            cards (list of card objects): cards the player is currently holding
            rps (str): "hand" signal a player is throwing for rock-paper-scissors
            cumulative_val (int): cumulative value points of cards player is holding
        
        Author: Olivia
        """
        self.id = id
        self.hand = cards if cards is not None else []
        self.rps = rps
        self.cumulative_val = cumulative_val
        
    def add_card(self, card):
        """ Adds a card to players hand by adding the cumulative value to the cards point value.
        
        card: The card that is added to the hand.
        Author: Jayla
        """
       
        self.hand.append(card)
        self.cumulative_val += card.value_points
        
    def choose_card(self):
        """A player chooses which card the want to place from the first three cards in their hand against their openent.
        
        Returns:
             The selected card being placed or None if there is no card to place.
        Author: Anthony
        """
        selection = self.hand[:3]
        if len(selection) <= 1:
            return selection[0] if selection else None
        print(f"Player {self.id}, choose your card to play!\n")
        for card in selection:
            print(f"{selection.index(card)}. {card}\n")
        while True:
            pick = input(f"Player {self.id}, input 1 - {len(selection)}: ").strip()
            if pick.isdigit() and 1 <= int(pick) <= len(selection):
                return selection[int(pick) - 1]
            print(f"Invalid input, enter a number from 1 to {len(selection)}.\n")
            
    def place_card(self):
        """Returns first card for a players hand"
        
        Returns: The first card of a player.
        Author: Deanna
        """
        if len(self.hand) == 0:
            return None
        card = self.hand[0]
        return card
          
    def remove_card(self, card):
        """Removes a card from a players hand by subtracting the 

        Args:
            card: The card that is removed.
        
        Author: Deanna
        """
        self.hand.remove(card)
        self.cumulative_val -= card.value_points
    
    def top_to_bottom(self, card):
        """Removes and adds a card to the hand.
        
        Args:
            card: The card that is removed and then added added.
        
        Author: Anthony
        """
        self.remove_card(card)
        self.add_card(card)
        
    def choose_rps(self):
        """Prompts the player to choose rock paper or scissors for a game of rps.
        
        Args:
            None
            
        Author: Anthony
        """
        options = {"r": "rock", "p": "paper", "s": "scissors"}
        while True:
            choice = input(f"Player {self.id} Choose rock (r), paper (p), or scissors (s):").strip().lower()
            if choice in options:            # "r" -> "rock"
                choice = options[choice]

            if choice in options.values():   # now "rock", "paper" or "scissors"
                self.rps = choice
                return choice

            print("Invalid input, make sure your choice is r, p, s (or the full word).\n")

    def __str__(self):
        """Returns a string with the players id, points, rps decision, and their hand.
        
        Author: Jayla
        """
        cards_str = ", ".join(str(card) for card in self.hand) if self.hand else "No cards"
        return (
            f"Player {self.id} | Points: {self.cumulative_val} | "
            f"RPS: '{self.rps}' | Hand ({len(self.hand)}): [{cards_str}]"
        )

    def __repr__(self):
        """returns a string with the players id, cards in their hand, how many points they have.
                
        Author: Anthony
        """
        return f"Player(id={self.id}, cards={len(self.hand)}, pts={self.cumulative_val})"


class Card:
    """Represents a card's values and name, used in comparison to each other."""
    def __init__(self, card_name, suit, value_points=0, rank=None):
        """Defines attributes for the Card class

        Args:
            card_name (str): name of the card (e.g Queen of Hearts)
            suit (str)): suit of card
            value_points (int): numerical value of the card
            
        Author: Olivia
        """
        self.card_name = card_name
        self.suit = suit
        self.value_points = value_points
        self.rank = rank
        
    def compare_to(self, other: 'Card'):
        """Compares two cards rank against one another determining which cards tie, wins, or loses. 
        
        Args: 
            other: The other card thats being compared 
         
         Returns:
            compares two cards and returns 0 if cards tie, 1 if one card wins, -1 if a card loses
                
        Author: Jayla
        """
        
        if self.rank == "joker" and other.rank == "joker":
            return 0
        elif self.rank == "joker" and other.rank == "K":
            return 1
        elif self.rank == "joker" and other.rank != "K":
            return -1
        elif other.rank == "joker" and self.rank == "K":
            return -1
        elif other.rank == "joker" and self.rank != "K":
            return 1
        elif self.value_points > other.value_points:
            return 1
        elif self.value_points < other.value_points:
            return -1
        return 0

    def __str__(self):
        """Returns a cards name and how many points its worth.
                
        Author: Anthony
        """
        return f"{self.card_name} ({self.value_points} pts)"

    def __repr__(self):
        """Returns the string with information of a card.
                
        Author: Anthony
        """
        return self.__str__()


class Game:
    """Handles all game logic with each round as well as player elimination. 
    Main algorithm appears here for comparisons as well as player kicking.
    """
    def __init__(self, players=None):
        """Initializes the players, deck, players eliminated, and the current round its on.

        Args:
          players: list of players in the game.
                
        Author: Anthony
        """
        self.players = players if players is not None else []
        self.deck = []
        self.eliminated = []
        self.current_round = 1
    
    def import_deck(self, filepath):
        """Reads a JSON file of cards and returns a list of Cards objects.

         Args:
            filepath (str): path to the JSON file

        Returns:
            list[Cards]: one Card object per entry in the file
            
        Author: Anthony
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
            deck.append(Card(name, suit, card["value"], card["rank"]))
        self.deck = deck
        return deck
        
    def deal(self, deck):
        """Takes a deck object and deals cards amongst the players in the current game.
        
        Args:
            deck: a deck object to be dealt
        
        Author: Anthony
        """
        player_count = len(self.players)
        if player_count < 3:
            raise ValueError("Need 3 or more players to play game")
        random.shuffle(deck)
        card_count = 0
        for card in deck:
            self.players[card_count % player_count].add_card(card)
            card_count += 1
    
    def play_rps(self, player1: Player, player2: Player):
        """Runs and returns the winner of a rock paper scissors game.
        
        Args:
            player1: one player that will play rps
            player2: another player that will play rps
        
        Returns:
            winner: the winning player
        Author: Anthony
        """
        while True:
            choice1 = player1.choose_rps()
            choice2 = player2.choose_rps()
            print(f"Player {player1.id} threw {choice1}, Player {player2.id} threw {choice2}.\n")
            if choice1 == choice2:
                print("Tie, choose again!\n")
                continue
            winner = player1 if (choice1 == "rock" and choice2 == "scissors") or (choice1 == "scissors" and choice2 == "paper") or (choice1 == "paper" and choice2 == "rock") else player2
            print(f"Player {winner.id} wins the rps\n")
            return winner
        
    def eliminate_player(self, player : Player):
        """Eliminates the passed in player and redistributes cards to others.
        
        Args:
            player: player to be eliminated
        
        Returns:
            true if there is only one remaining player, else false
        
        Author: Anthony
        """
        print(f"Player {player.id} has been eliminated.\n")
        self.players.remove(player)
        self.eliminated.append(player)
        if player.hand and len(self.players) >= 2:
            to_be_dealt = []
            for card in list(player.hand):
                to_be_dealt.append(card)
                player.remove_card(card)
            random.shuffle(to_be_dealt)
            card_count = 0
            player_count = len(self.players)
            for card in to_be_dealt:
                self.players[card_count % player_count].add_card(card)
                card_count += 1
            print("Cards have been redistributed amongst remaining players.\n")
        
        return True if len(self.players) == 1 else False
    
    def next_player(self, player):
        """Returns the index of each player, showing whos turn it is.
        Args: 
          player: the current player  
        Returns: the next player whos going to play a turn.
        Author: Anthony
        """
        index = self.players.index(player)
        return self.players[(index + 1) % len(self.players)]
        
    def player_kicked(self):
        """Determines how a player is eliminated based on the amount of their cards and their cumulative point value. If two players are tied
        they are prompted to play rps, if three or more players are tied they are promped to do a random dice roll calling the play_dice method. 
     
        Returns: 
        player: The player that is being eliminated.  
     
         Author: Deanna
        """
        least_cards = len(self.players[0].hand)
        players_tied = []
        for player in self.players:
            if len(player.hand) < least_cards:
                least_cards = len(player.hand)
        for player in self.players:
            if len(player.hand) == least_cards:
                players_tied.append(player)
        if len(players_tied) == 1:
            return players_tied[0]

        least_points = players_tied[0].cumulative_val
        lowpoint_tied = []
        for player in players_tied:
            if player.cumulative_val < least_points:
                least_points = player.cumulative_val
        for player in players_tied:
            if player.cumulative_val == least_points:
                lowpoint_tied.append(player)
        if len(lowpoint_tied) == 1:
            return lowpoint_tied[0]
        if len(lowpoint_tied) == 2:
            winner = self.play_rps(lowpoint_tied[0], lowpoint_tied[1])
            if winner == lowpoint_tied[0]:
                return lowpoint_tied[1]
            return lowpoint_tied[0]
        return self.play_dice(lowpoint_tied)

    def play_dice(self, players_tied):
        """Determines who the losers are from rolling dice, and if two or more players get a low dice roll they roll again until 
        a loser is eliminated.

        Args: 
            players_tied: A list of tied players

        Returns: 
             Player: The loser of the game who got the lowest dice roll.
        Technique: technique 3, F strings
        Author: Deanna
        """

        while True:
         player_roll = {}
         for player in players_tied:
            dice_roll = random.randint(1, 6)
            player_roll[player] = dice_roll
            print(f"Player {player.id} rolled a {dice_roll}!\n")

         lowest_roll = player_roll[players_tied[0]]
         for player in players_tied:
                if player_roll[player] < lowest_roll:
                    lowest_roll = player_roll[player]
         losers = []
         for player in players_tied:
            if player_roll[player] == lowest_roll:  
                losers.append(player)
         if len(losers) == 1:
          return losers[0]
         players_tied = losers
            
    def next_round(self):
        """Iterates the round counter to start the next round."""
        self.current_round += 1
    
    def play_round(self):
        """The round logic for how a round is played returning the player who gets eliminated at the end of the round.
        Author: Anthony
        """
        print(f"Round {self.current_round}\n")
        for go_around in range(1, 4):
            print(f"Go-around {go_around} of 3 \n")
            if self.play_go_around():
                return True
            print(str(self))
        kicked = self.player_kicked()
        print(f"End of round {self.current_round}: "
              f"Player {kicked.id} is kicked out!\n")
        return self.eliminate_player(kicked)
    
    def fight_calculate(self, attacker, defender):
        """Takes two chosen cards from each player fighting, and decides the winner
        based on card values and types.
        
        Args:
            attacker: the first player in the order
            defender: the next player in order
            
        Returns:
            The winner and loser players
        
        Author: Anthony
        """
                
        card1 = attacker.choose_card()
        card2 = defender.choose_card()
        print(f"Player {attacker.id} plays {card1} vs Player {defender.id} plays {card2}\n")
        if card1.rank == "J" or card2.rank == "J":
            print("Power card Jack has been played, time for rock-paper-scissors to decide the winner!\n")
            winner = self.play_rps(attacker, defender)
        else:
            result = card1.compare_to(card2)
            if result == 1:
                winner = attacker
            elif result == -1:
                winner = defender
            else:
                print("Tied cards, rock-paper-scissors for the winner!\n")
                winner = self.play_rps(attacker, defender)
        if winner == attacker:
            loser = defender
            win_card = card1
            lose_card = card2
        else:
            loser = attacker
            win_card = card2
            lose_card = card1
        
        yoinked = [lose_card]
        if win_card.rank == "K":
            yoinked = [lose_card] + [card for card in loser.hand if card is not lose_card][:2]
            print(f"King was a winning card, steal the losers top 3 cards from player {loser.id}!\n")    
        winner.top_to_bottom(win_card)
        for card in yoinked:
            loser.remove_card(card)
            winner.add_card(card)
        
        if win_card.rank == "Q" and loser.hand:
            random.shuffle(loser.hand)
            print(f"Queen wins, player {loser.id} gets their hand shuffled!\n")
        print(f"Player {winner.id} wins this fight!")
        return winner, loser

    def play_go_around(self):
        """Provides functionality for one rotation amongst all players.
        
        Returns:
            If there is only one player remaining
        
        Author: Anthony
        """
        
        players_copy = list(self.players) #note copy made in case of player removal during a round
        for attacker in players_copy:
            if attacker not in self.players:
                continue
            defender = self.next_player(attacker)
            winner, loser = self.fight_calculate(attacker, defender)
            if not loser.hand:
                if self.eliminate_player(loser) == True:
                    return True
        return False
    
    def play_game(self):
        """Plays a game with each round until there is one player last standing.

        Returns:
              the winner of the whole game.
        Author: Anthony
        
        
        """
        while len(self.players) > 1:
            if self.play_round():
                break
            self.next_round()
            print(str(self))
        winner = self.players[0]
        print(f"Player {winner.id} is the last one standing and wins the game!")
        return winner

    def __str__(self):
        """Returns a string with the game state, deck size, cards, and players.
        Author: Jayla
        
        """
        players_str = "\n  ".join(str(player) for player in self.players) if self.players else "None"
        return (
            f"Game State:\n"
            f"  Deck Size: {len(self.deck)} cards\n"
            f"  Players ({len(self.players)}):\n"
            f"  {players_str}"
        )       
