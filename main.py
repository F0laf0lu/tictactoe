print("WELCOME TO TIC TAC TOE")

print('''
    INSTRUCTIONS
      
    PLAYER ONE - X
    PLAYER TWO - O
      
    Enter a number between 1 - 9 to make a move
''')

board_dict = {}
for i in range(1,10):
    board_dict[i] = " "


print(board_dict)

def print_board():
    print(
        f'''
  {board_dict[1]} | {board_dict[2]} | {board_dict[3]}
----|---|----
  {board_dict[4]} | {board_dict[5]} | {board_dict[6]}
----|---|----
  {board_dict[7]} | {board_dict[8]} | {board_dict[9]}

'''
    )

def valid_move(move):
    if move not in range(1,10):
        return False
    
    if board_dict[move] != " ":
        return False
    return True

def is_winning_move(player_piece, board):
    p, b = player_piece, board

    return((b[1] == b[2] == b[3] == p) or
           (b[4] == b[5] == b[6] == p) or
           (b[7] == b[8] == b[9] == p) or
           (b[1] == b[4] == b[7] == p) or
           (b[2] == b[5] == b[8] == p) or 
           (b[3] == b[6] == b[9] == p) or
           (b[1] == b[5] == b[9] == p) or
           (b[3] == b[5] == b[7] == p))


players = ["Player one", "Player two"]
pieces = {"Player one": "X", "Player two": "O"}

while True:
    curr = players[0]
    piece = pieces[curr]
    print(f'{curr} turn')

    move = int(input("Enter a number between 1 and 9: "))

    if not valid_move(move):
        print("Invalid move, try again")
        continue
    
    board_dict[move] = piece
    print_board()

    if is_winning_move(piece, board_dict):
        print(f"{curr} has won the game")
        break

    if all(v != " " for v in board_dict.values()):
        print("It's a draw")
        break
    
    players.append(players.pop(0))

