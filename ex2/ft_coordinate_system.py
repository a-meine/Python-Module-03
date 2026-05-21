#!/usr/bin/env python3


import math


def distance_3d(
        p1: tuple[float, float, float],
        p2: tuple[float, float, float] = (0.0, 0.0, 0.0)
        ) -> float:
    """this fuction calculates the distance between two 3d
    points.
    it give nonly one it assumes the second to be the center.
    arguments are float 3-tuple
    it retrurns the distance (float) """
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    return distance


def get_player_pos() -> tuple[float, float, float]:
    """
    This function:
        • Asks the user for the new player coordinates in the format x,y,z
        • Handles improper inputs
        • Retries until a valid set of coordinates is provided
        • Returns a tuple containing the player’s current 3D coordinates
    """
    while True:
        print("Enter new coordinates as floats, in format 'x,y,z': ", end="")
        user_input: str = input()
        try:
            user_list: list[float] = []
            for element in user_input.split(sep=","):
                number: float = float(element)
                user_list.append(number)
            point = tuple(user_list)
            if len(point) != 3:
                raise ValueError
            break
        except ValueError:
            print("Invalid syntax")
    return point


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n\n")
    # now doing the first point
    print("Get a first set of coordinates")
    point1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {point1}")
    print(f"it includes: X={point1[0]}, Y={point1[1]}, Z={point1[2]}")
    print(f"Distance to center: {distance_3d(point1):.5}")
    # now doing the second point
    print("Get a second set of coordinates")
    point2: tuple[float, float, float] = get_player_pos()
    print(f"Got a second tuple: {point2}")
    print(f"it includes: X={point2[0]}, Y={point2[1]}, Z={point2[2]}")
    print("Distance between the 2 sets of coordinates: ",
          f"{distance_3d(point1, point2):.5}")
