let board = ["", "", "", "", "", "", "", "", ""];
let gameActive = true;
const statusDisplay = document.getElementById('status-display');

async function makeMove(index) {
    if (board[index] !== "" || !gameActive) return;

    // Human Move
    board[index] = "X";
    updateUI();
    statusDisplay.innerText = "Processing Minimax algorithm...";
    statusDisplay.style.color = "#8892b0";
    gameActive = false; 

    // Fetch AI Move
    try {
        const response = await fetch('http://127.0.0.1:8000/api/v1/play', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ board: board })
        });

        const data = await response.json();
        board = data.board;
        updateUI();

        // Check End Conditions
        if (data.winner === "X") {
            statusDisplay.innerText = "ERROR: Human victory detected.";
            statusDisplay.style.color = "#38bdf8";
        } else if (data.winner === "O") {
            statusDisplay.innerText = "SYSTEM WIN: You have been defeated.";
            statusDisplay.style.color = "#ff3366";
        } else if (data.winner === "Tie") {
            statusDisplay.innerText = "STALEMATE: Optimal play detected from both sides.";
            statusDisplay.style.color = "#ffffff";
        } else {
            statusDisplay.innerText = "Awaiting human move...";
            statusDisplay.style.color = "#ff3366";
            gameActive = true; 
        }
    } catch (error) {
        statusDisplay.innerText = "Server connection lost.";
        console.error("Error:", error);
    }
}

function updateUI() {
    for (let i = 0; i < 9; i++) {
        const cell = document.getElementById(`cell-${i}`);
        cell.innerText = board[i];
        cell.className = "cell"; 
        if (board[i] === "X") cell.classList.add("x");
        if (board[i] === "O") cell.classList.add("o");
    }
}

function resetGame() {
    board = ["", "", "", "", "", "", "", "", ""];
    gameActive = true;
    statusDisplay.innerText = "Awaiting human move...";
    statusDisplay.style.color = "#ff3366";
    updateUI();
}