#!/usr/bin/env python3

import pytest
import os
from subprocess import run
from pathlib import Path

HERE = Path(__file__).parent
prg = HERE / 'day3.py'

def run_prg(*args):
    """run the program from its own folder, return (exit code, output)"""
    result = run([prg, *args], cwd=HERE, capture_output=True, text=True)
    return result.returncode, (result.stdout + result.stderr).strip()

# --------------------------------------------------
def test_exists():
    assert os.path.isfile(prg)

# --------------------------------------------------
def test_usage():
    for flag in ['-h', '--help']:
        rv, out = run_prg(flag)
        assert rv == 0
        assert out.lower().startswith('usage')

# --------------------------------------------------
@pytest.mark.parametrize('input, expected', [
    (""".....
.....
.....
.....
.....""", '0'),
    ("""#...#
.....
.....
.....
#...#""", '1'),
    (""".#..#
.....
.....
.#..#
.....""", '1'),
    (""".....
.....
.##..
.##..
.....""", '1'),
    ("""#.###
.##.#
##.##
.#.#.
.##.#""", '1'),
    ("""#..#
.##.
.##.
#..#""", '2'),
    ("""#...#
.....
..#.#
.....
#.#.#""", '2'),
    ("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""", '2'),
    (""".##..
.##.#
.....
#.##.
..##.""", '2'),
    ("""#.#.#
.....
#.#.#
.....
#.#.#""", '5'),
    ("""#####
#####
#####
#####
#####""", '30')
])
def test_part1(input, expected):
    rv, out = run_prg('-i', input)
    assert rv == 0
    assert out == expected
