#!/usr/bin/env python3

import os
import random
import re
import string
from subprocess import getstatusoutput, getoutput

prg = './day_2-corrected.py'

# --------------------------------------------------
def test_exists():
    """exists"""
    assert os.path.isfile(prg)

# --------------------------------------------------
def test_usage():
    """usage"""
    for flag in ['-h', '--help']:
        rv, out = getstatusoutput(f'{prg} {flag}')
        assert rv == 0
        assert re.match("usage", out, re.IGNORECASE)

# --------------------------------------------------
def test_part1():
    cases = {'roygbv': '11','vbgyor': '30','vvvvvv': '35'}
    for instructions in cases:
        rv, out = getstatusoutput(f'{prg} -i {instructions}')
        assert rv == 0
        assert out == cases[instructions]

# --------------------------------------------------
def test_part2():
    cases = {'rybryb': '32', 'vrvbvg': '33','groovyyoyo': '55','roygbvroygbvroygbv': '103'}
    for instructions in cases:
        rv, out = getstatusoutput(f'{prg} -i {instructions} -r')
        assert rv == 0
        assert out == cases[instructions]
