from enum import Enum


class Mark(Enum):
    X = "X"
    O = "O"
    EMPTY = " "


class Mode(Enum):
    Single = "1"
    Versus = "2"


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
    whoPlays = 1
    cell = -1
    moves = 0
    print(grid(state))
    while not isGameOver(cell, state):  # TODO: implement isGameOver
        if moves == 9:
            print("Draw! Shake hands.")
            return
        whoPlays = not whoPlays
        if whoPlays:  # TODO: implement validInput
            cell = int(input("Player 1 (X), pick a cell: ..."))
            state[cell] = Mark.X.value  # TODO: implement validMove (catch)
        else:
            cell = int(input("Player 2 (O), pick a cell: ..."))
            state[cell] = Mark.O.value  # TODO: implement validMove (catch)
        moves += 1
        print(grid(state))
    if whoPlays:
        print("Player 1 has won!")
    else:
        print("Player 2 has won!")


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
