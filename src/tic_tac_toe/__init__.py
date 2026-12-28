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
        
def game(mode: Mode):
    match mode:
        case Mode.Single: 
            print("Single player mode selected.")
        case Mode.Versus: 
            print("Two-players mode selected.")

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


def grid(states):
    placeholder = """
    {} | {} | {}
    ---+----+---
    {} | {} | {}
    ---+----+---
    {} | {} | {}
    """
    return placeholder.format(state for state in states)
