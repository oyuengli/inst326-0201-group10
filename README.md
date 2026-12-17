# Man Up!

**INST326-0201 Group 10 Final Project**

Man Up! is a multiplayer, turn-based card game played in the terminal, built in Python. Players go head to head each go-around, steal cards from one another, and one player is knocked out at the end of every round. The last player standing wins. Put down your best card so you can Man Up!

## Table of Contents

- [How to Play](#how-to-play)
- [Card Rankings and Power Cards](#card-rankings-and-power-cards)
- [Getting Started](#getting-started)
- [Running the Demo](#running-the-demo)
- [Playing a Full Game](#playing-a-full-game)
- [Running the Tests](#running-the-tests)
- [Repository Structure](#repository-structure)
- [Code Overview](#code-overview)
- [Team](#team)

## How to Play

**Setup**

- The game needs **3 or more players**.
- A standard 54-card deck (52 cards plus 2 jokers, loaded from `deck.json`) is shuffled and dealt out evenly, one card at a time, around the table.

**Rounds and go-arounds**

- A round has **3 go-arounds**.
- In each go-around, every player attacks the **next player** in turn order.
- In a fight, each player chooses one card from the **top 3 cards** of their hand. The higher-value card wins.
- The winner **steals** the loser's played card, and the winner's own played card moves to the bottom of their hand.
- If a player runs out of cards during a fight, they are eliminated immediately.

**Elimination at the end of a round**

After the third go-around, one player is kicked out:

1. The player with the **fewest cards** is eliminated.
2. If players are tied, the one with the **lowest cumulative point value** (the sum of the values of the cards they hold) is eliminated.
3. If two players are still tied, they play **rock-paper-scissors**, and the loser is eliminated.
4. If three or more players are still tied, everyone **rolls a die**. The lowest roll is eliminated, and tied low rollers roll again until one loser remains.

An eliminated player's cards are shuffled and redistributed among the remaining players. Then the next round begins. **The last player standing wins.**

## Card Rankings and Power Cards

| Card | Value | Notes |
|---|---|---|
| Ace | 1 | Lowest card |
| 2 - 10 | 2 - 10 | Face value |
| Jack (J) | 11 | **Power card:** any fight involving a Jack is decided by rock-paper-scissors |
| Queen (Q) | 12 | **Power card:** if a Queen wins, the loser's hand is shuffled |
| King (K) | 13 | **Power card:** if a King wins, the winner steals the loser's top 3 cards instead of 1 |
| Joker | 14 | Loses to every card **except** the King, which it beats. Joker vs. Joker is a tie |

If the two cards tie in value, the fight is decided by rock-paper-scissors.

## Getting Started

**Prerequisites**

- Python 3 (developed and tested with Python 3.13)
- No third-party packages are needed to play. The game uses only the standard library (`json`, `random`).
- `pytest` is optional, for running the tests.

**Clone the repository**

```bash
git clone https://github.com/oyuengli/inst326-0201-group10.git
cd inst326-0201-group10
```

## Running the Demo

`project.py` sets up a 3-player game with some staged starting hands and plays a single go-around:

```bash
python project.py
```

You will be prompted in the terminal to choose cards (and to throw rock, paper, or scissors when a fight calls for it). Players share one keyboard and take turns entering their choices.

## Playing a Full Game

To play from the first deal through to a winner, use `Game.play_game()`:

```python
import inst326final_classes as g

players = [g.Player(1), g.Player(2), g.Player(3)]
game = g.Game(players)
deck = game.import_deck("deck.json")
game.deal(deck)
game.play_game()
```

## Running the Tests

```bash
python -m pytest test_game.py
```

The current test checks that the player with the fewest cards is the one kicked at the end of a round.

## Repository Structure

| File | Description |
|---|---|
| `README.md` | Project overview, game rules, and usage instructions. |
| `inst326final_classes.py` | The game logic: the `Player`, `Card`, and `Game` classes. |
| `project.py` | Demo script that stages a 3-player game and runs one go-around. |
| `test_game.py` | Unit tests for the game logic. |
| `deck.json` | Card data for the 54-card deck (suit, rank, value, code). |
| `contributions.csv` | Record of each team member's individual function contributions. |

## Code Overview

**`Player`**: holds a player's hand, running point total, and rock-paper-scissors choice.
- `add_card`, `remove_card`, `top_to_bottom` manage the hand and keep the point total in sync.
- `choose_card` lets the player pick from their top 3 cards.
- `choose_rps` prompts for rock, paper, or scissors.

**`Card`**: a single card with a name, suit, point value, and rank.
- `compare_to` compares two cards, with the Joker/King special case.

**`Game`**: runs the match from start to finish.
- `import_deck` loads the cards from JSON, and `deal` shuffles and distributes them.
- `fight_calculate` resolves a single fight, including the Jack, Queen, and King power-card effects.
- `play_go_around`, `play_round`, and `play_game` run the game loop.
- `player_kicked` picks who is eliminated at the end of a round, using `play_rps` and `play_dice` to break ties.
- `eliminate_player` removes a player and redistributes their cards.

## Team

| Name | Contributions |
|---|---|
| Olivia | `Player.__init__`, `Card.__init__`, `README.md` |
| Jayla | `Player.add_card` |
| Deanna | `Player.place_card`, `Player.remove_card`, `Game.player_kicked`, `Game.play_dice` |
| Anthony | `Player.top_to_bottom`, `Game.import_deck`, `Game.deal`, `Game.play_rps`, `Game.eliminate_player` |

Per-function authorship is based on the `Author:` tags in the docstrings and on `contributions.csv`. Edit this table to reflect everyone's final contributions.
