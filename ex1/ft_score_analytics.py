#!/usr/bin/env python3

""" This exercises focus on data mangemnat of
    the given sys.argv.
    MODULE REFERENCE

    although the subject does not explicitly enphasize this
    it required a copy of the sys.argv to be made.
    The ubject makes no disitincitn here between the
    two type: "shallow" and "deep" type of copying.
    the difference is about container vs element,
    lists are examples of  container and the values insde
    are elements, so:
        - shallow copies the container ans keeps
            a "pointer" to the original elements
        - deep copies both.
    so if you mutate (aka: modifiy) the container nothing happens in either
    cases, but if you mutate the element of the elements of the copy
    of a shoallow copy you will be also mutating those of the original
    A important note: in python string are immutable.
    this means that for this module a shallow and a deep copies
    will always have the same effective behavior

About allowed methods:
- - - - - - - - - - -
starting this exercise, some built-in method are explicity
allowed as part of built-in class method (eg. class methods of tuple)
this inclde for example: .append .extend .copy
docs at:  https://docs.python.org/3/library/stdtypes.html
            (under: Immutable Sequence Types)
special for list[]: https://docs.python.org/3.10/tutorial/datastructures.html

before findign ot that the .append is allowed the above code
was already written.

Although not included in the instructions:
    "tarting with this project, and when properly introduced by an exercise,
     you will be able to use each new Python data structure and all
     its associated class methods."
The strings must be implicit, becasue:
    - Strings are much more fundamental in pythons
    - The Sequence Types include strings as elements
    - It is absolutely not in the sprit of exercis to rewrite split
for these reasons all neccasary string methods will be used apropriately
"""

import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    user_args = sys.argv[1:]
    if not len(user_args):
        print("No scores provided. Usage: python3 ft_score_analytics.py",
              " <score1> <score2> ...")
    else:
        no_exception: bool = True
        score_list: list[int] = [0] * len(user_args)
        # i: int = 0
        for i in range(len(user_args)):
            try:
                score_list[i] = int(user_args[i])
            except ValueError:
                # No need for TypeErro (None passes as a string)
                # No need for QverFlowError (python handles infinetley)
                print(f"Invalid parameter: {user_args[i]}")
                no_exception = False
        if no_exception:
            print(f"Scores processed: {score_list}")
            print(f"Total playes:     {len(score_list)}")
            print(f"Total score:      {sum(score_list)}")
            print(
                "Average score:   ",
                f"{sum(score_list) / len(score_list)}")
            print(f"High score:       {max(score_list)}")
            print(f"Low score:        {min(score_list)}")
            print(f"Score range:      {max(score_list) - min(score_list)}")


if __name__ == "__main__":
    ft_score_analytics()


# user_args = sys.argv[1:]
# user_args = list(sys.argv[1:])
# user_args: list[str] = sys.argv[:]
