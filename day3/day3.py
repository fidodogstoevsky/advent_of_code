#!/usr/bin/env python3

import argparse
from pathlib import Path
from itertools import combinations
import clingo
from collections import defaultdict
from operator import itemgetter

# -------------------------------------
def get_args():
    """Get command line arguments"""

    parser = argparse.ArgumentParser(
        description='AoC day 3',
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)

    parser.add_argument('-i',
                        '--input',
                        help='squares input',
                        metavar='input',
                        default='input.txt')

    args = parser.parse_args()

    if Path(args.input).is_file():
        args.input = Path(args.input).read_text().strip()

    return args

# --------------------------------------------------
def main():
    args = get_args()
    coords = get_coords(args.input)
    #print(coords)
    cols = group(coords)
    #print(cols)
    print(search(cols))

# --------------------------------------------------
def get_coords(grid):
    rows = grid.split('\n')
    coords = []
    for r, row in enumerate(rows):
        for c, col in enumerate(row):
            if col == '#':
                coords.append((r,c))
    return coords

# --------------------------------------------------
def group(coords):
    grouped = defaultdict(list)
    for coord in coords:
        grouped[coord[1]].append(coord[0])
    for group in grouped:
        #print(grouped[group])
        grouped[group] = list(combinations(grouped[group], 2))
    return grouped

# --------------------------------------------------
def search(cols):
    matches = set()
    for current in cols:
        #print(f'at column {current}')
        for edge in cols[current]:
            for other in cols:
                if current != other:
                    #print(f'searching for a match for {edge} in {other}')
                    for other_edge in cols[other]:
                        if other_edge == edge and (abs(edge[0]-edge[1]) == abs(other-current)):
                            if current < other:
                                matches.add((other_edge, edge, current, other))
                            else:
                                matches.add((other_edge, edge, other, current))
    return len(matches)

# --------------------------------------------------
if __name__ == '__main__':
    main()
