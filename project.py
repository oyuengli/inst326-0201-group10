import json, inst326final_classes


def main():
    player1 = inst326final_classes.Player(1)
    player2 = inst326final_classes.Player(2)
    players = [player1, player2]
    
    game = inst326final_classes.Game(players)
    deck = game.import_deck("deck.json")
    game.deal(deck)

    print(player1)
    print(player2)

   

if __name__ == "__main__":
    main()