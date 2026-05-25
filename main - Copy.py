import random

# Board: stores display values
game = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"]
]

# Maps number string -> [row, col]
choice = {
    "1": [0, 0], "2": [0, 1], "3": [0, 2],
    "4": [1, 0], "5": [1, 1], "6": [1, 2],
    "7": [2, 0], "8": [2, 1], "9": [2, 2],
}

winning_combos = [
    [1, 2, 3], [4, 5, 6], [7, 8, 9],   # rows
    [1, 4, 7], [2, 5, 8], [3, 6, 9],   # columns
    [1, 5, 9], [3, 5, 7]                # diagonals
]

user_moves = []
pc_moves   = []
game_is_on = True


def game_board():
    print()
    for i in range(3):
        print(f"  {game[i][0]} | {game[i][1]} | {game[i][2]}")
        if i < 2:
            print("  ----------")
    print()


def all_taken():
    """Return all squares already claimed by either player."""
    return user_moves + pc_moves


def get_user_choice():
    """Prompt until the user gives a valid, unclaimed square (1-9)."""
    while True:
        raw = input("Your move (1-9): ").strip()

        if not raw.isdigit():
            print("  Please enter a number between 1 and 9.")
            continue

        if raw not in choice:          # covers 0 and >9
            print("  Please enter a number between 1 and 9.")
            continue

        if raw in all_taken():
            print("  That square is already taken. Choose another.")
            continue

        return raw


def get_computer_choice():
    """Pick a random square not already taken."""
    available = [sq for sq in choice if sq not in all_taken()]
    return random.choice(available)


def place_move(square, symbol):
    """Put 'O' or 'X' on the board at the given square."""
    row, col = choice[square]
    game[row][col] = symbol


def check_winner():
    """
    Check all winning combos for both players.
    Returns 'user', 'computer', 'draw', or None (game still going).
    """
    user_int = list(map(int, user_moves))
    pc_int   = list(map(int, pc_moves))

    for combo in winning_combos:
        if all(sq in user_int for sq in combo):
            return "user"
        if all(sq in pc_int  for sq in combo):
            return "computer"

    if len(all_taken()) == 9:
        return "draw"

    return None   # game continues


def game_start():
    global game_is_on

    # --- User turn ---
    user_sq = get_user_choice()
    user_moves.append(user_sq)
    place_move(user_sq, "O")

    print(f"\n  You played square {user_sq}.")
    game_board()

    result = check_winner()
    if result:
        if result == "user":
            print("  🎉 You win! Congratulations!")
        elif result == "draw":
            print("  It's a draw!")
        game_is_on = False
        return

    # --- Computer turn ---
    pc_sq = get_computer_choice()
    pc_moves.append(pc_sq)
    place_move(pc_sq, "X")

    print(f"  Computer played square {pc_sq}.")
    game_board()

    result = check_winner()
    if result:
        if result == "computer":
            print("  💻 Computer wins! Better luck next time.")
        elif result == "draw":
            print("  It's a draw!")
        game_is_on = False


# ---------- Main ----------
print("\n  Welcome to Tic-Tac-Toe!")
print("  You are O  |  Computer is X\n")
game_board()

while game_is_on:
    game_start()
