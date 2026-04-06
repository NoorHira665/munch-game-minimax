import util
from game import Game
from munch import State
from human import HumanPlayer
import agent

def create_player(player_type, character):
    if player_type == "human":
        return HumanPlayer(character)
    elif player_type == "random":
        return agent.RandomPlayer(character)
    elif player_type == "minimax":
        return agent.MinimaxPlayer(character)
    else:
        raise ValueError(f"Invalid player type: {player_type}. Please choose from [human,random, minimax]")

def main():
    player1_type = util.get_arg(1)
    player2_type = util.get_arg(2)
    
    player1 = create_player(player1_type, 'X')  
    player2 = create_player(player2_type, 'O') 
    init_state = State()
    game = Game(init_state, player1, player2) #creating a game instance with given player instances and initial state of board
    loser, visited_states = game.play()

    print(f"{loser} loses")
    for i, state in enumerate(visited_states):
        util.pprint(state)

if __name__ == "__main__":
    main()