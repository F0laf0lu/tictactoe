#!/usr/bin/env python

import asyncio
import json

from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosedOK
from websockets.asyncio.server import broadcast
import random
import string

from tictactoe import TicTacToe


game_counter = 1
GAMES = {}

def generate_id():
    return ''.join(random.choices(string.ascii_letters, k=8))

async def start_game(websocket, player_name):
    game = TicTacToe(player_name)
    id = generate_id()
    connected = {websocket}
    GAMES[id] = game, connected
    print("starting new game", id)
    print("Waiting for second player.....")

    msg = json.dumps({"type":"start_game", "game_id":id, "player_joined":False})
    await websocket.send(msg)
    # await play(websocket, id)
    
async def join_game(websocket, game_id, event):
    print(f"Joining tic tac toe game with ID {game_id}")
    game, connected = GAMES.get(game_id, None)
    print("============GAME",game)
    print(GAMES)
    if game is None:
        await error(websocket, "Game not found. Invalid game id")
    else:
        game.player_two = event.get('name')
        connected.add(websocket)
        msg = json.dumps({"type":"start_game", "game_id":game_id, "player_joined":True})
        broadcast(connected, msg)
    

async def play(websocket, game_id):
    print("Playing game=======")
    game, connected = GAMES.get(game_id)
    print(game.player_one, game.player_two)
    game.print_board()
    msg = json.dumps({"type":"play", "board":game.board})
    broadcast(connected, msg)





async def error(websocket, message):
    event = {
        "type":"error",
        "message":message,
    }
    await websocket.send(json.dumps(event))




async def handler(websocket):
    while True:
        try:
            message = await websocket.recv()
            event = json.loads(message)
            if event["type"] == 'start_game':
                client_name = event.get("name")
                if not client_name:
                    await error(websocket, "Name is required")
                await start_game(websocket, client_name)
            elif event["type"] == 'join_game':
                client_name = event.get("name")
                if not client_name:
                    await error(websocket, "Name is required")
                game_id = event.get("game_id")
                if not game_id:
                    await error(websocket, "Game ID is required")
                await join_game(websocket, game_id, event)
            elif event["type"] == 'play':
                pass
        except ConnectionClosedOK:
            break
        # print(event)


async def main():
    async with serve(handler, "", 8001) as server:
        await server.serve_forever()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Server stopped by user")