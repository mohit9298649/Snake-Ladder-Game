
import random
import time

# Snakes: head position -> tail position
snakes = {
    99: 54,
    70: 55,
    52: 42,
    25: 2,
    95: 72,
    87: 36
}

# Ladders: bottom position -> top position
ladders = {
    4: 25,
    13: 46,
    33: 49,
    50: 69,
    63: 81,
    77: 96
}

# Players
players = {
    "Player 1": 0,
    "Player 2": 0
}


def display_board():
    print("\n========== SNAKE & LADDER BOARD ==========\n")

    for row in range(9, -1, -1):

        numbers = []

        for col in range(10):

            if row % 2 == 0:
                position = row * 10 + col + 1
            else:
                position = row * 10 + (9 - col) + 1

            player_here = ""

            for name, pos in players.items():
                if pos == position:
                    player_here += name[-1]

            if player_here:
                cell = f"[{player_here}]"
            elif position in snakes:
                cell = " S "
            elif position in ladders:
                cell = " L "
            else:
                cell = f"{position:3}"

            numbers.append(f"{cell:>4}")

        print(" ".join(numbers))

    print("\nS = Snake | L = Ladder")
    print("Player 1 = 1 | Player 2 = 2")
    print("\n==========================================\n")


def roll_dice():
    return random.randint(1, 6)


def move_player(player):
    input(f"{player}, press Enter to roll the dice...")

    dice = roll_dice()

    print(f"\n{player} rolled: {dice}")

    current_position = players[player]
    new_position = current_position + dice

    # Check winning condition
    if new_position > 100:
        print("You need an exact number to reach 100!")
        return False

    players[player] = new_position

    print(f"{player} moved to {new_position}")

    # Check for snake
    if new_position in snakes:
        print("Oh no! Snake bite!")
        players[player] = snakes[new_position]
        print(f"Moved down to {players[player]}")

    # Check for ladder
    elif new_position in ladders:
        print("Great! You found a ladder!")
        players[player] = ladders[new_position]
        print(f"Climbed up to {players[player]}")

    display_board()

    # Winner check
    if players[player] == 100:
        print(f"\nCongratulations! {player} wins the game!")
        return True

    return False


def start_game():

    print("================================")
    print("       SNAKE & LADDER GAME")
    print("================================")

    display_board()

    while True:

        for player in players:

            winner = move_player(player)

            if winner:
                return


# Start the game
if __name__ == "__main__":
    start_game()

