from typing import List, Optional

WIN_PATTERNS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board: List[str]) -> Optional[str]:
    for combo in WIN_PATTERNS:
        a, b, c = combo
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def available_moves(board: List[str]) -> List[int]:
    return [i for i, cell in enumerate(board) if cell == " "]


def minimax(board: List[str], is_maximizing: bool, ai_marker: str, human_marker: str) -> int:
    result = winner(board)
    if result == ai_marker:
        return 1
    if result == human_marker:
        return -1
    if not available_moves(board):
        return 0

    if is_maximizing:
        best_score = -10
        for move in available_moves(board):
            board[move] = ai_marker
            score = minimax(board, False, ai_marker, human_marker)
            board[move] = " "
            best_score = max(best_score, score)
        return best_score

    best_score = 10
    for move in available_moves(board):
        board[move] = human_marker
        score = minimax(board, True, ai_marker, human_marker)
        board[move] = " "
        best_score = min(best_score, score)
    return best_score


def best_move(board: List[str], ai_marker: str = "X", human_marker: str = "O") -> int:
    best_score = -10
    best_choice = 0
    for move in available_moves(board):
        board[move] = ai_marker
        score = minimax(board, False, ai_marker, human_marker)
        board[move] = " "
        if score > best_score:
            best_score = score
            best_choice = move
    return best_choice


if __name__ == "__main__":
    board = [" "] * 9
    board[0], board[1], board[4], board[5] = "X", "O", "X", "O"
    print("Best move for X (0-8):", best_move(board))
