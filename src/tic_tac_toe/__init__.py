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
    1. Single Player (Soon)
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
    while True:  # TODO: implement isGameOver
        print(grid(state))
        if whoPlays:  # TODO: implement validInput
            cell = int(input("Player 1 (X), pick a cell: ..."))
            state[cell] = Mark.X.value  # TODO: implement validMove (catch)
        else:
            cell = int(input("Player 2 (O), pick a cell: ..."))
            state[cell] = Mark.O.value  # TODO: implement validMove (catch)
        whoPlays = not whoPlays


def grid(state):
    placeholder = """
    {} | {} | {}
   ---+---+---
    {} | {} | {}
   ---+---+---
    {} | {} | {}
    """
    return placeholder.format(*state)
