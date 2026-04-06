from game import Player
import random
class RandomPlayer(Player): 
    def choose_action(self, state):
        possible_actions = state.actions(self.character)
        chosen_action = random.choice(possible_actions)
        return chosen_action

class MinimaxPlayer(Player):
    def choose_action(self,state):
        highest_score = float('-inf') #starting with -infinity to ensure any valid score will be higher
        chosen_action = None

        for action in state.actions(self.character):
            next_state = state.clone().execute(action) 
            curr_score = self.Min_Value(next_state, depth=1, curr_char=self.opponent(self.character)) 
            if curr_score > highest_score: #if the evaluated score is better than the best so far, choose that action
                highest_score = curr_score
                chosen_action = action
        
        return chosen_action
     
    def Min_Value(self,state,depth, curr_char): #Represents the opponent's (minimizer) move
        if state.game_over():
            return self.evaluation(state,depth)
        
        v = float('inf') #starting with infinity to ensure any valid score will be lower
        for action in state.actions(curr_char):
            next_state = state.clone().execute(action)
            v = min(v,self.Max_Value(next_state,depth+1, self.opponent(curr_char))) 
        return v


    
    def Max_Value(self,state,depth, curr_char): #Represents the maximizer's move
        if state.game_over():
            return self.evaluation(state,depth)
        v = float('-inf')

        for action in state.actions(curr_char):
            next_state = state.clone().execute(action)
            v = max(v,self.Min_Value(next_state,depth+1, self.opponent(curr_char)))
        return v
    
    def evaluation(self,state,depth): 
        #evaluates a score for each terminal state of the game, maximizer tries to maximize this score and vice versa
        if state.loser() == self.character:
            return -1/depth  
        else:
            return 1/depth
        
    def opponent(self, character):
        return 'O' if character == 'X' else 'X'