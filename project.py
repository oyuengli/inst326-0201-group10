import inst326final_classes


def main():
    player1 = inst326final_classes.Player(1)
    player2 = inst326final_classes.Player(2)
    player3 = inst326final_classes.Player(3)
    players = [player1, player2, player3]
    
    game = inst326final_classes.Game(players)
    deck = game.import_deck("deck.json")
    
    staged_hands = [
        (player1, [("J", "hearts"), ("9", "spades")]),
        (player2, [("7", "clubs"), ("K", "spades")]),
        (player3, [("5", "diamonds"), ("3", "hearts"), ("8", "diamonds"), ("Q", "hearts")]),
    ]
    
    for player, cards in staged_hands:
        for rank, suit in cards:
            player.add_card(take_card(deck, rank, suit))
    game.deal(deck)
    
    show_hands(players, "Starting hands")
    print("=== Go-around: every player attacks the player to their left ===\n")
    game.play_go_around()
    show_hands(game.players, "After the go-around")

def show_hands(players, label):
    print(f"--- {label} ---")
    for p in players:
        top = ", ".join(str(c) for c in p.hand[:4])
        print(f"Player {p.id}: {len(p.hand)} cards, {p.cumulative_val} pts | top: {top}")
    print()

def take_card(deck, rank, suit):
    """Pulls a specific card out of the deck so the demo can stage it."""
    for card in deck:
        if card.rank == rank and card.suit == suit:
            deck.remove(card)
            return card
    raise ValueError(f"{rank} of {suit} not found in deck")

if __name__ == "__main__":
    main()