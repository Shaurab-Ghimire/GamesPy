tiktac = [None, None, None, None, None, None, None, None, None]

winningcombination = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6],
]

flag = 0
num = 0
win = None


def board(tictac):
    for i in range(0, 9, 3):
        print(tictac[i : i + 3])


def check_winner():
    for combination in winningcombination:
        a, b, c = combination

        if tiktac[a] is not None and tiktac[a] == tiktac[b] == tiktac[c]:
            return tiktac[a]

    return None


while num < 9 and win is None:

    board(tiktac)

    if flag % 2 == 0:
        player = "X"
    else:
        player = "O"

    try:
        position = int(input(f"Player {player}, enter position (1-9):😎 "))
    except ValueError:
        print("Error: Please enter a valid number!🥱")
        continue

    index = position - 1

    if position < 1 or position > 9:
        print("Error : Position must be between 1 and 9!😫")
        continue

    if tiktac[index] is not None:
        print("Error : This position is already occupied. Try again!😴")
        continue

    tiktac[index] = player
    num += 1
    flag += 1

    win = check_winner()

board(tiktac)

if win is not None:
    print(f"Congratulations! Player {win} wins!😘")
else:
    print("It's a draw!,sorry")
