ffrom inst326final_classes import Card, Player, Game

def test_lowest_card_amount():
  """Checks if a player with the lowest amount of cards is kicked or eliminated."""
  player1 = Player(1)
  player2 = Player(2)
  player3 = Player(3)
  
  card1 = Card("6 of spades", "spades", 6, "6")
  card2 = Card("J of hearts", "hearts", 11, "J")
  card3 = Card("Q of diamonds", "diamonds", 12, "Q")
  card4 = Card("8 of spades", "spades", 8, "8")
  card5 = Card("4 of hearts", "hearts", 4, "4")

  player1.add_card(card1)
  player2.add_card(card2)
  player3.add_card(card3)
  player3.add_card(card4)
  player1.add_card(card5)
  
  game = Game([player1, player2, player3])
  result = game.player_kicked()
  assert result == player2


def test_add_card_updates_hand_and_value():
  """Checks that adding cards appends them to the hand and updates cumulative_val."""
  player1 = Player(1)
  card1 = Card("6 of spades", "spades", 6, "6")
  card2 = Card("4 of hearts", "hearts", 4, "4")

  player1.add_card(card1)
  player1.add_card(card2)

  assert len(player1.hand) == 2
  assert player1.hand == [card1, card2]
  assert player1.cumulative_val == 10


def test_player_kicked_with_zero_cards():
  """Checks if a player with zero cards is kicked when others hold cards."""
  player1 = Player(1)
  player2 = Player(2)
  player3 = Player(3)

  card1 = Card("6 of spades", "spades", 6, "6")
  card2 = Card("Q of diamonds", "diamonds", 12, "Q")

  player1.add_card(card1)
  player2.add_card(card2)

  game = Game([player1, player2, player3])
  result = game.player_kicked()
  assert result == player3


def test_player_kicked_tie_on_card_count():
  """Checks that a player is still returned when multiple players tie for the fewest cards."""
  player1 = Player(1)
  player2 = Player(2)
  player3 = Player(3)

  card1 = Card("6 of spades", "spades", 6, "6")
  card2 = Card("J of hearts", "hearts", 11, "J")
  card3 = Card("Q of diamonds", "diamonds", 12, "Q")
  card4 = Card("8 of spades", "spades", 8, "8")

  player1.add_card(card1)
  player2.add_card(card2)
  player3.add_card(card3)
  player3.add_card(card4)

  game = Game([player1, player2, player3])
  result = game.player_kicked()
  assert result in [player1, player2]
