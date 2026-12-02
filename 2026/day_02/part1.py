import os

from operator import itemgetter
from pprint import PrettyPrinter


def load_data(target):
    if target == 'SAMPLE':
        #return 'obbvb'
        #return 'roygbv'
        #return 'vbgyor'
        return 'vvvvvv'
    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n').pop()


# Read      1201
# Plan      1205
# Break     1210
# Plan      1229
# Code      1235
# Debug     1255 (poor math reasoning)
# Solved    1305


# red       0
# orange    1
# yellow    2
# green     3
# blue      4
# violet    5

# The furthest hop is moving 6 to the next index of current color.

# Given the current color c and a target color t,
# if (mod c) < (mod t): (mod t) - (mod c)
# elif c == t: 6
# elif (mod t) < (mod c): 6 - (mod c) + (mod t)

if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 2.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    ops = load_data(target)

    lookup = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5}

    total = 0
    idx = 0
    c = 'r'
    for t in ops:
        #print('On {} at {}, moving to {}'.format(c, idx, t))
        vc = lookup[c] % 6
        vt = lookup[t] % 6
        steps = 0
        if vc < vt:
            steps = vt - vc
        elif vt < vc:
            steps = 6 - vc + vt 
        else:
            steps = 6
        #print('    moved {} steps'.format(steps))
        c = t
        total += steps
        idx += steps

    print('Moved {} total steps'.format(total))

