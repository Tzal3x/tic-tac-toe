from enum import Enum

VALID_CELLS = range(9)


class Mark(Enum):
    X = "X"
    O = "O"


class Mode(Enum):
    Single = "1"
    Versus = "2"


class Player(Enum):
    Player1 = 0
    Player2 = 1


def main() -> None:
    game(menu())


def menu() -> Mode:
    contents = """
== TIC-TAC-TOE ==
Choose your mode:
    1. Single Player (coming soon)
    2. Two Players
"""
    print(contents)
    while True:
        mode = input("Either 1 or 2: ... ")
        if mode in (member.value for member in Mode):
            return Mode(mode)
        else:
            print("No such option.")


def game(mode: Mode):
    match mode:
        case Mode.Single:
            playSingle()
        case Mode.Versus:
            playVersus()


def playSingle():
    print("Single player mode selected.")
    raise NotImplementedError("This game mode has not been implemented yet.")


def playVersus():
    print("Two-player (versus) mode selected.")
    state: list[int | str] = list(range(9))
    whoPlays = 1  # 0 = Player 1, 1 = Player 2
    cell = -1
    moves = 0
    print(grid(state))
    while not isGameOver(cell, state):
        whoPlays = not whoPlays
        if moves == 9:
            print("Draw! Shake hands.")
            return
        if whoPlays:
            cell = makeLegalMove(state, whoPlays)
            state[cell] = Mark.O.value
        else:
            cell = makeLegalMove(state, whoPlays)
            state[cell] = Mark.X.value
        moves += 1
        print(grid(state))
    print(f"Player {int(whoPlays) + 1} has won!")


def makeLegalMove(state, player):
    while True:
        try:
            cell = int(input(f"{int(player) + 1}, pick a cell: ..."))
        except ValueError:
            print("Invalid input. Pick a valid number 0-8.")
            continue
        if cell not in VALID_CELLS:
            print("Not a valid cell. Pick another number")
            continue
        if not isinstance(state[cell], int):
            print("Previous moves can't be overwritten. Pick another cell.")
            continue
        return cell


def isGameOver(cell, state) -> bool:
    if cell == -1:
        return False
    victorylines = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )
    return any(
        all(state[i] == state[cell] for i in line)
        for line in victorylines
        if cell in line
    )


def grid(state):
    placeholder = """
    {} | {} | {}
   ---+---+---
    {} | {} | {}
   ---+---+---
    {} | {} | {}
    """
    return placeholder.format(*state)
