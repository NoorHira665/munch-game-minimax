from game import Player
from munch import State

class HumanPlayer(Player):
    def choose_action(self, state):
        possible_actions = state.actions(self.character)
        for index, action in enumerate(possible_actions):
                print(f'{index}: {action}')
        action_index = int(input('Please choose an action by entering the corresponding index: '))
        while action_index < 0 or action_index >= len(possible_actions): #check to ensure given index is within range
              action_index = int(input('Please enter a valid action index: '))
        chosen_action = possible_actions[action_index]
        return chosen_action
        