#!/usr/bin/env python3

import argparse
import os
from pathlib import Path
from itertools import cycle

COLORS = 'roygbv'
SORT_ORDER =  COLORS[0] + COLORS[::-1]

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

    if os.path.isfile(args.instructions):
        args.instructions = Path(args.instructions).read_text().strip()
    elif set(args.instructions) - set(COLORS):
        parser.error(f"Input {args.instructions} must be a file or must contain only 'r','o','y','g','b','v'")
    return args

# -------------------------------------
def main():
    """run traversal on the instructions, possibly rearranged first"""
    args = get_args()
    instructions = rearrange(args.instructions) if args.rearrange else args.instructions
    print(traverse(instructions))

# --------------------------------------------------
def traverse(instructions):
    """traverses the roygbv sequence to find the next waypoint given by the instructions"""
    my_iter = cycle('roygbv')
    # CORRECTION: replace custom generator with itertools cycle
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
def traverse_arithmetic(instructions):
    """another way of writing the traversal, without a generator"""
    pos, distance = 0, 0
    for waypoint in instructions:
        target = COLORS.index(waypoint)
        step = (target - pos - 1) % 6 + 1
        distance += step
        pos = target
    return distance

# --------------------------------------------------
def rearrange(instructions):
    """rearrange the symbols in the instructions to maximize distance"""
    return ''.join(sorted(instructions, key=SORT_ORDER.index))

# --------------------------------------------------
if __name__ == '__main__':
    main()
