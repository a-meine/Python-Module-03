#!/usr/bin/env python3


from random import randint


def ft_data_alchemist() -> None:
    print("=== Game Data Alchemist ===")
    ini_list: list[str] = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma',
                           'Gregory', 'john', 'kevin', 'Liam']
    cap_all: list[str] = [str.capitalize(player) for player in ini_list]
    only_cap: list[str] = [mem for mem in ini_list if mem[0].isupper()]
    print(f"all capitlised: {cap_all}")
    print(f"ony capital names: {only_cap}")
    new_dict: dict[str, int] = {mem: randint(1000, 9000) for mem in cap_all}
    print(f"new dict: {new_dict}")


if __name__ == "__main__":
    ft_data_alchemist()
