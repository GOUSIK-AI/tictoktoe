from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Import our hard logic
from ai_logic import check_winner, get_best_move

app = FastAPI(title="NEXUS Tic-Tac-Toe Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

class GameState(BaseModel):
    board: list[str]  # A list of 9 strings representing the grid

@app.post("/api/v1/play")
async def play_turn(state: GameState):
    # 1. Check if human already won somehow
    if check_winner(state.board):
        return {"board": state.board, "status": "game_over"}
    
    # 2. Let the AI calculate its unbeatable move
    best_move = get_best_move(state.board)
    if best_move != -1:
        state.board[best_move] = "O"
        
    # 3. Check if the AI won after making its move
    winner = check_winner(state.board)
    
    return {
        "board": state.board, 
        "status": "game_over" if winner else "ongoing",
        "winner": winner
    }