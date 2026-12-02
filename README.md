# INST326-0201 Group 10 Final Project: Man Up!

## Project Background

  The game is a card game, which is a spin off to chess. Each player will have a random selection of seven types of men, ranked from Jester to King. The players will place down their top cards and rotate in a clockwise direction, with the objective to capture a weaker card from the person next to them. A player that places a card of higher rank on another player has the ability to steal the lower ranked card. Each player will have three turns per round, the person with the least amount of cards at the end of the round will be kicked out of the game.
There may be exceptions or special conditions regarding elimination. 

If a chosen eliminated player holds a jester card, they swap card decks with the player with the most cards and the latter is eliminated. The jester card is discarded.
If all players at the end of the round hold the same amount of cards, the eliminated player is selected if they have the lowest number of cumulative value points (determined by the rank of each card). If all players have the same amount of cumulative value points, their  
 Players will also have complexities in their cards as well, such as “steal all”, “shuffle cards”, “battle”(rock, paper, scissors), etc. Then the next round begins, time restarts, the last person standing will win. Therefore put down your best man, so you can Man Up! 


## Prerequisites

* Python 3.14

## Repository Structure

| File | Description |
|---|---|
| `README.md` | Project overview, game rules, and documentation. |
| `inst326final_classes.py` | Contains the foundational `Players`, `Cards`, and `Game` class definitions. |
| `project.py` | Contains preliminary `Player`, `Card`, and `Game` class structures. |
| `deck.json` | Stores the card data used for the game's deck. |
| `inst326.txt` | Additional project-related text file. |
