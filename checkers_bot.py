# checkers_bot.py
from datetime import datetime
import random
import sys
import copy
from checkers.game import Game  # pip install checkers

# Piece values for evaluation
MAN_VALUE = 1
KING_VALUE = 3

def evaluate_game(game, bot_player):
    """
    Simple static evaluation:
      +points for bot_player pieces, -points for opponent pieces.
    If game over, return a large value depending on winner.
    """
    if game.is_over():
        winner = game.get_winner()  # None, 1, or 2
        if winner is None:
            return 0
        return 9999 if winner == bot_player else -9999

    # count pieces
    score = 0
    for piece in game.board.pieces:
        if piece.captured:
            continue
        val = KING_VALUE if piece.king else MAN_VALUE
        if piece.player == bot_player:
            score += val
        else:
            score -= val

    # small mobility bonus: more legal moves -> slightly better
    try:
        moves = game.get_possible_moves()
        # if it's bot's turn, bonus positive; else negative
        if game.whose_turn() == bot_player:
            score += 0.1 * len(moves)
        else:
            score -= 0.1 * len(moves)
    except Exception:
        pass

    return score

def minimax(game, depth, maximizing_player, bot_player):
    """
    Depth-limited minimax. We create deep copies for children so we don't need undo.
    Returns (best_score, best_move) where best_move is [from, to].
    """
    if depth == 0 or game.is_over():
        return evaluate_game(game, bot_player), None

    possible_moves = game.get_possible_moves()
    if not possible_moves:
        return evaluate_game(game, bot_player), None

    best_move = None

    if maximizing_player:
        max_eval = -float("inf")
        for mv in possible_moves:
            child = copy.deepcopy(game)
            # mv is like [9, 13]
            child.move(mv)
            eval_score, _ = minimax(child, depth - 1, False, bot_player)
            if eval_score > max_eval:
                max_eval = eval_score
                best_move = mv
        return max_eval, best_move
    else:
        min_eval = float("inf")
        for mv in possible_moves:
            child = copy.deepcopy(game)
            child.move(mv)
            eval_score, _ = minimax(child, depth - 1, True, bot_player)
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = mv
        return min_eval, best_move

def pick_bot_move(game, bot_player, depth=4):
    """
    Choose bot move using minimax. If none found, pick a legal capture if available or random move.
    Lower depth (3-4) is recommended for interactive runs.
    """
    maximizing_player = (game.whose_turn() == bot_player)
    score, best_move = minimax(game, depth, maximizing_player, bot_player)
    if best_move is None:
        all_moves = game.get_possible_m_

if __name__ == "__main__":
    # Create a new game
    game = Game()

    bot_player = 1   # you can change to 2 if you want the bot to go second

    print("Starting Checkers Game!")
    print(game.board)

    # Main game loop
    while not game.is_over():
        print("\nTurn:", game.whose_turn())

        if game.whose_turn() == bot_player:
            print("Bot thinking...")
            move = pick_bot_move(game, bot_player)
            print("Bot move:", move)
            game.move(move)
        else:
            # Random opponent for now (so you can test)
            moves = game.get_possible_moves()
            move = moves[0]   # change to random.choice(moves) if you want randomness
            print("Opponent move:", move)
            game.move(move)

        print(game.board)

    print("\nGame Over!")
    print("Winner:", game.get_winner())

