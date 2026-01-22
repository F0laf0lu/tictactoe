class TicTacToe:
    def __init__(self, player_one, player_two=None):
        self.board = {}
        self.player_one = player_one
        self.player_two = player_two
        self.players = [self.player_one, self.player_two]
        self.pieces = {self.player_one: "X", self.player_two: "O"}
        self.initialize_board()
    
    def initialize_board(self):
        """Initialize the game board with empty spaces"""
        for i in range(1, 10):
            self.board[i] = " "
    
    def print_welcome(self):
        """Print welcome message and instructions"""
        print("WELCOME TO TIC TAC TOE")
        print('''
    INSTRUCTIONS
      
    PLAYER ONE - X
    PLAYER TWO - O
      
    Enter a number between 1 - 9 to make a move
        ''')
    
    def print_board(self):
        """Print the current game board"""
        print(
            f'''
  {self.board[1]} | {self.board[2]} | {self.board[3]}
----|---|----
  {self.board[4]} | {self.board[5]} | {self.board[6]}
----|---|----
  {self.board[7]} | {self.board[8]} | {self.board[9]}

'''
        )
    
    def valid_move(self, move):
        """Check if a move is valid"""
        if move not in range(1, 10):
            return False
        
        if self.board[move] != " ":
            return False
        return True
    
    def is_winning_move(self, player_piece):
        """Check if the current player has won"""
        p, b = player_piece, self.board
        
        return ((b[1] == b[2] == b[3] == p) or
                (b[4] == b[5] == b[6] == p) or
                (b[7] == b[8] == b[9] == p) or
                (b[1] == b[4] == b[7] == p) or
                (b[2] == b[5] == b[8] == p) or 
                (b[3] == b[6] == b[9] == p) or
                (b[1] == b[5] == b[9] == p) or
                (b[3] == b[5] == b[7] == p))
    
    def is_board_full(self):
        """Check if the board is completely filled"""
        return all(v != " " for v in self.board.values())
    
    def make_move(self, player, move, piece):
        """Make a move on the board"""
        self.board[move] = piece
    
    def switch_player(self):
        """Switch to the next player"""
        self.players.append(self.players.pop(0))
    
    def get_current_player(self):
        """Get the current player"""
        return self.players[0]
    
    def get_current_piece(self):
        """Get the current player's piece"""
        return self.pieces[self.get_current_player()]
    
    def play_game(self):
        """Main game loop"""
        self.print_welcome()
        
        while True:
            curr_player = self.get_current_player()
            curr_piece = self.get_current_piece()
            
            print(f'{curr_player} turn')
            self.print_board()
            
            try:
                move = int(input("Enter a number between 1 and 9: "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue
            
            if not self.valid_move(move):
                print("Invalid move, try again")
                continue
            
            self.make_move(curr_player, move, curr_piece)
            
            if self.is_winning_move(curr_piece):
                self.print_board()
                print(f"{curr_player} has won the game!")
                break
            
            if self.is_board_full():
                self.print_board()
                print("It's a draw!")
                break
            
            self.switch_player()


# Create and start the game
if __name__ == "__main__":
    game = TicTacToe("48573x")
    game.player_two = "djdh67"
    game.play_game()