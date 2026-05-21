#!/usr/bin/env python3


import random


def ft_achievement_tracker() -> None:
    """will use a large fixed list of achieve-
    ments to randomly assign a set to a player. Choose a random
    number of achievements,then pick this number of achievements from
    the list to build and return the set.
    The randomization has been maximized by adding it to
    both numer of achievments as well as the achivment themselves
    """
    print("=== Achievement Tracker System ===")
    achivments: set[str,] = {'Crafting Genius', 'Strategist', 'World Savior',
                             'Speed Runner', 'Survivor', 'Master Explorer',
                             'Treasure Hunter', 'Unstoppable', 'First Steps',
                             'Collector Supreme', 'Untouchable', 'Sharp Mind',
                             'Boss Slayer'}
    num_players = 4
    players: list[set[str]] = [set() for _ in range(num_players)]
    for i in range(len(players)):
        num_achievment: int = random.randint(3, 10)
        players[i] = set(random.sample(list(achivments), num_achievment))
        """Reason: sampling depricated for set python3 3.9, see below"""
    alice, bob, charlie, dynal = players
    names: list[str,] = ["Alice", "bob", "Charlie", "Dylan"]
    print("📋 All acheivemt for each player are:\n")
    for i in range(len(players)):
        # zip could be used but it may not be allowed
        print(f"Player {names[i]}: ", end="")
        print(f"{players[i]}")
    print("\n")
    print("🤝 Common achievment: ", end="")
    """ this if else statment is to write more nicely
     an empty set. Python print empty sets as 'set()'
     the brackets are not the default for sets but python use them
     to distinquish between them emppt dict printed as dict{}"""
    if set.intersection(alice, bob, charlie, dynal):
        print(set.intersection(alice, bob, charlie, dynal))
    else:
        print("no common achievment")
    print("\n")
    for i in range(len(players)):
        print(f"⭐ Only {names[i]} has: ", end="")
        union_of_other: set[str] = set()
        for j in range(len(players)):
            if j != i:
                union_of_other |= players[j]
        if players[i].difference(union_of_other):
            print(f"{players[i].difference(union_of_other)}")
        else:
            print("No unique achivment for this player")
    print("\n")
    for i in range(len(players)):
        print(f"❌ {names[i]} is missing: ", end="")
        print(f"{achivments.difference(players[i])}")


if __name__ == "__main__":
    ft_achievement_tracker()


"""
 DeprecationWarning: Sampling from a set deprecated
 since Python 3.9 and will be removed in a subsequent version.
  players[i] = set(random.sample(achivments, 5))
"""
