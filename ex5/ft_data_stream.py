#!/usr/bin/env python3


# import sys
# import tracemalloc
import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    """ The idea here is to "have" aka genrate infinite data
        but storing only one element in memory at a time"""
    actions: set[str,] = {'eat', 'sleep', 'grab', 'run', 'move',
                          'climb', 'release', 'swim'}
    players: set[str,] = {"Bob", "Alice", "Charlie", "Dylan"}
    while True:
        random_action = random.choice(list(actions))
        random_player = random.choice(list(players))
        yield (random_player, random_action)


def consume_event(rdm_list: list[tuple[str, str]]
                  ) -> Generator[tuple[str, str], None, None]:
    while rdm_list:
        # if not rdm_list:
        # raise StopIteration
        rdm_index: int = random.randint(0, len(rdm_list) - 1)
        yielded_elemt: tuple[str, str] = rdm_list[rdm_index]
        del rdm_list[rdm_index]
        yield yielded_elemt


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    """genrating 1000 random sets and printing them"""
    iterator1 = gen_event()
    for i in range(10):
        player, event = next(iterator1)
        print(f"Event {i}: ", end="")
        print(f"Player {player} did action {event}")
    print("")
    """genrating again a list of 10 tuples from the same func"""
    iterator2 = gen_event()
    rdm_list: list[tuple[str, str]] = []
    for i in range(10):
        player, event = next(iterator2)
        rdm_list.append((player, event))
    # print(rdm_list)
    iterator3 = consume_event(rdm_list)
    # for i in range(10):
    # """ now using iterator
    """here we show: automatic vs manual calling of next()
    on iterator objects
    unlike while loop, the for loop automatically calls:
    __iter__ and __next__ on the"""
    for removed_element in consume_event(rdm_list):
        # removed_element = next(iterator3)
        print(f"removing: {removed_element}")
        print(f"the rest of the list: {rdm_list}")


"""
A well-written loop that doesn’t accumulate results has streaming behavior
    already.

Generators don’t magically use less memory than
 “do work → use result → discard result”.
"""
"""The code that produces the values and the code that consumes them are
glued together."""
# tracemalloc.start()
# x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3,
#      4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(sys.getsizeof(x))
# print(sys.getsizeof(range(1, 41)))
# y = iter(x)
# print(next(y))
# print(next(y))
# print(next(y))
# print(next(y))
# current, peak = tracemalloc.get_traced_memory()
# print(f"Current: {current / 1024 / 1024 / 1024 / 1024:.2f} B")
# print(f"Peak: {peak / 1024 / 1024 / 1024 / 1024:.2f} B")
# tracemalloc.stop()
