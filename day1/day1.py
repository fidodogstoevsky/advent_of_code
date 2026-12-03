import argparse
from collections import defaultdict
from operator import mul
from functools import reduce
from collections import Counter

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
                        type=argparse.FileType('rt'),
                        default='AoC1.txt')

    return parser.parse_args()

# -------------------------------------
def main():
    args = get_args()
    file_list = [line.strip() for line in args.file]
    mydict = item_count(file_list)
    sorted_ids = list({int(key): value for key, value in sorted(mydict.items(), key = lambda item: item[1], reverse=True)})
    most_common = sorted_ids[:3]
    least_common = sorted_ids[(len(sorted_ids)-3):]
    print(f"three most common IDs: {most_common}. Their product: {reduce(mul, most_common)}")
    print(f"three least common IDs: {least_common}. Their product: {reduce(mul, least_common)}")

# --------------------------------------------------
def item_count(my_list):
    counts = defaultdict(int)
    for item in my_list:
        counts[item] += 1
    return dict(counts)

# --------------------------------------------------
if __name__ == '__main__':
    main()
