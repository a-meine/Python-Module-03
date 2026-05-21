#!/usr/bin/env python3

import sys


def ft_inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    entries = sys.argv[1:]
    if not entries:
        print("No parameters were entered")
        return
    invetory: dict[str, int] = {}
    for entry in entries:
        try:
            temp_list: list[str,] = entry.split(sep=":")
            if len(temp_list) != 2:
                raise Exception(f"Error - invalid parameter '{entry}'")
            key: str = str(temp_list[0])
            if key in invetory:
                raise Exception(f"Redundant item '{key}' - discarding")
            value: int = int(temp_list[1])
            invetory[key] = value
        except ValueError as e:
            print(f"Quantity error for '{temp_list[1]}': {e}")
        except Exception as e:
            print(e)
    print(f"The inventory: {invetory}")
    # for i in invetory.keys():
    # print(i)
    print(list(invetory.keys()))
    sum_of_items: int = sum(invetory.values())
    print(f"Total quantity of all items is: {sum_of_items}")
    for item in invetory:
        print("item {item} represents "
              f"{100 * (invetory[item]/sum_of_items):.2f}%")
    rare_item: str = list(invetory.keys())[0]
    for key in invetory:
        if invetory[key] < invetory[rare_item]:
            rare_item = key
    print(f"the rarest item is: {rare_item}")
    abudant_item: str = list(invetory.keys())[0]
    for key in invetory:
        if invetory[key] > invetory[abudant_item]:
            abudant_item = key
    print(f"the most abundant item is: {abudant_item}")


if __name__ == "__main__":
    ft_inventory_system()
