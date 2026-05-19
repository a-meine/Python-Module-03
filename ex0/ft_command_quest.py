#!/usr/bin/env python3


import sys


def commnand_quest() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) - 1:
        print(f"Arguments received: {len(sys.argv) - 1}")
        i: int = 1
        while i < len(sys.argv):
            print(f"Argument {i}:         {sys.argv[i]}")
            i += 1
    else:
        print("No argument provided")
    print(f"Total arguments:    {len(sys.argv)}")


if __name__ == "__main__":
    commnand_quest()
