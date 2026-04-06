# munch-minimax

A terminal-based Munch game with a Minimax AI agent. The player who fills the last cell on the board loses.

## How the Game Works

Two players take turns filling rectangular regions on a 3x3 grid. Each turn, a player claims a rectangle of empty cells (up to 2x2). The game ends when no empty cells remain, and whoever made the last move loses.

## Player Types

| Type | Description |
|---|---|
| `human` | Pick a move manually from a numbered list |
| `random` | Picks a random valid move each turn |
| `minimax` | AI that thinks ahead to force the opponent into losing |

## How Minimax Works

The Minimax agent searches through all possible future game states, alternating between maximizing its own score and minimizing the opponent's. It evaluates terminal states using depth so it prefers winning faster and losing slower:

```
Win:  +1/depth
Loss: -1/depth
```

## Setup

No dependencies beyond the Python standard library.

```bash
python main.py <player1> <player2>
```

Examples:

```bash
python main.py minimax human     # AI vs you
python main.py minimax random    # AI vs random
python main.py human human       # two humans
```

## Project Structure

```
munch-minimax/
├── main.py      # Entry point, sets up players and starts the game
├── game.py      # Game loop and player base class
├── munch.py     # Board state, actions, and game rules
├── agent.py     # Random and Minimax player implementations
├── human.py     # Human player with terminal input
└── util.py      # Argument parsing and colored terminal output
```
