#!/usr/bin/env python

"""Client using the asyncio API."""
import asyncio
from websockets.asyncio.client import connect
import json
import random
import string
import sys

uri = "ws://localhost:8001"

def generate_random_name():
    chars = string.ascii_lowercase + string.digits
    random_string = ''.join(random.choices(chars, k=10))
    return random_string

name = generate_random_name()

def print_board(board):
    """Print the current game board"""
    print(
            f'''
  {board[1]} | {board[2]} | {board[3]}
----|---|----
  {board[4]} | {board[5]} | {board[6]}
----|---|----
  {board[7]} | {board[8]} | {board[9]}

'''
        )


async def play(websocket, game_id):
    # msg = {"type":"player", "game":game_id}
    raw = await websocket.recv()
    msg = json.loads(raw)
    print(msg)



async def start_game():
    async with connect(uri) as websocket:
        client_message = {"type":"start_game", "name":name}
        await websocket.send(json.dumps(client_message))
        
        while True:
            raw = await websocket.recv()
            msg = json.loads(raw)
            
            if msg['player_joined'] == False:
                print(f"Waiting for player to join game - {msg["game_id"]}")
            elif msg['player_joined'] == True:
                print("Player joined! Game starting...")
                break
        await play(websocket, msg.get("game_id"))
        
                

async def join_game(game_id):
    async with connect(uri) as websocket:
        message = {"type":"join_game", "game_id":game_id, "name":name}
        await websocket.send(json.dumps(message))

        raw = await websocket.recv()
        msg = json.loads(raw)
        print("Player joined! Game starting...")
        await play(websocket, game_id)


async def main():
    while True:
        print("\n=== Game Menu ===")
        print("1. Start new game")
        print("2. Join game")
        print("3. Exit")

        option = input("Enter Option: ").strip()

        if option == '1':
            print("Starting game...")
            await start_game()
            break
        elif option == '2':
            print("Joining game...")
            game_id = input("Provide the game id: ")
            await join_game(game_id)
            break
        elif option == '3':
            print("Thank you for playing")
            sys.exit()
        else:
            print("Invalid option")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Game stopped")







# if __name__ == "__main__":
#     asyncio.run(start_game())