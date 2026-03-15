import math
import random 

class Player:
    def __init__(self, letter):
        self.letter = letter

class RandomComputerPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter) # Run the __init__ function from the Player class. equivalent to self.letter = letter 

    def get_move(self, game):
        square = random.choice(game.available_moves()) # chooses a random number from a list of arrays containing the index(positon) of available moves eg. [1, 6, 7, 8]
        return square

class HumanPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        valid_square = False
        val = None
        while not valid_square:
            square = input(self.letter + '\'s turn. Input move (0-8):')
            # validates the square position entered by the Human Player
            try: 
                val = int(square)
                if val not in game.available_moves():
                    raise ValueError
                valid_square = True
            except ValueError:
                print('Invalid square. Try again.')

        return val # converts the square position in to an Integer and returns it
    
