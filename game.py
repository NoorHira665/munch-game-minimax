from munch import State
import util

class Player:
    def __init__(self, character):
        self.character = character

    def choose_action(self,state):
        pass

    
class Game:
    def __init__(self, init_state, player_1, player_2):
        self.init_state = init_state
        self.player_1 = player_1
        self.player_2 = player_2

    def play(self):
        
        curr_state = self.init_state.clone()  #cloning the states so changes don't happen in place
        visited_states = [curr_state.clone()]

        curr_player = self.player_1
        move_number = 1
        while curr_state.game_over() == False:
            print(f"\nMove {move_number}, {curr_player.character}'s turn")
            action = curr_player.choose_action(curr_state.clone()) 
            curr_state.execute(action)
            print("New board after action:")
            util.pprint(curr_state)
            visited_states.append(curr_state.clone())

            if curr_player == self.player_1: #switching players after each turn
                curr_player = self.player_2
            else:
                curr_player = self.player_1
            move_number +=1
        
        return (curr_state.loser(), visited_states)

