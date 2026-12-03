#!/usr/bin/env python3

import argparse
from pathlib import Path

# -------------------------------------
def get_args():
    """Get command line arguments"""

    parser = argparse.ArgumentParser(
        description='AoC day 2: robot waypoint distance',
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)

    parser.add_argument('-i',
                        '--instructions',
                        help="robot instructions, as file or 'roygbv' sequence",
                        metavar='instructions',
                        default='input.txt')

    parser.add_argument('-r',
                        '--rearrange',
                        help='rearrange the instructions to optimize for distance',
                        action='store_true')

    args = parser.parse_args()

    if Path(args.instructions).is_file():
        args.instructions = Path(args.instructions).read_text().strip()
    elif any(char not in 'roygbv' for char in args.instructions):
        parser.error(f"Input {args.instructions} must be a file or must contain only 'r','o','y','g','b','v'")

    return args

# -------------------------------------
def main():
    """run traversal on the instructions, possibly rearranged first"""
    args = get_args()
    if args.rearrange:
        distance = traverse(rearrange(args.instructions))
    else:
        distance = traverse(args.instructions)
    print(distance)

# --------------------------------------------------
def roygbv():
    """a generator that creates an infinite sequence of roygbvroygbvroygbv..."""
    count = 0
    while True:
        yield 'roygbv'[count % 6]
        count += 1

# --------------------------------------------------
def traverse(instructions):
    """traverses the roygbv sequence to find the next waypoint given by the instructions"""
    my_iter = roygbv()
    distance = 0
    current = next(my_iter)
    for waypoint in instructions:
        current = next(my_iter)
        distance += 1
        while current != waypoint:
            current = next(my_iter)
            distance += 1
    return distance

# --------------------------------------------------
def rearrange(instructions):
    """rearrange the symbols in the instructions to maximize distance"""
    # from color c the longest move is c itself, then the color before c, then the color before that color, etc.
    # so we get the optimal color by starting at r and walking backward through the cycle
    SORT_ORDER = list('rvbgyo')
    instructions_list = list(instructions)
    instructions_list.sort(key=lambda val: SORT_ORDER.index(val))
    new_instructions = ''.join(instructions_list)
    return new_instructions

# --------------------------------------------------
if __name__ == '__main__':
    main()
