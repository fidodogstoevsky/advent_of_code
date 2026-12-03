import argparse
from collections import Counter
import math
import os
from pathlib import Path

# -------------------------------------
def get_args():
    """Get command line arguments"""

    parser = argparse.ArgumentParser(
        description='get IDs',
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)

    parser.add_argument('-f',
                        '--file',
                        help='Input file',
                        metavar='FILE',
                        default='AoC1.txt')

    args = parser.parse_args()

    if not os.path.isfile(args.file):
        parser.error(f"No such file: {args.file}")

    return args

# -------------------------------------
# using pathlib
def main():
    """Print the products of the three most and three least common IDs"""
    args = get_args()
    ids = Path(args.file).read_text().split()
    counts = Counter(ids)
    most = [int(k) for k, _ in counts.most_common(3)]
    least = [int(k) for k, _ in counts.most_common()[-3:]]
    print(f"three most common IDs: {most}. Their product: {math.prod(most)}")
    print(f"three least common IDs: {least}. Their product: {math.prod(least)}")

# -------------------------------------
# using a with-open block
def main_with_open():
    """"""
    args = get_args()
    with open(args.file) as file:
        counts = Counter(line.strip() for line in file if line.strip())
    most = [int(k) for k, _ in counts.most_common(3)]
    least = [int(k) for k, _ in counts.most_common()[-3:]]
    print(f"three most common IDs: {most}. Their product: {math.prod(most)}")
    print(f"three least common IDs: {least}. Their product: {math.prod(least)}")

# --------------------------------------------------
if __name__ == '__main__':
    main()
