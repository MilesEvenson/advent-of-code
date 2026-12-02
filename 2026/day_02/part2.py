import os

from operator import itemgetter
from pprint import PrettyPrinter


def load_data(target):
    if target == 'SAMPLE':
        #return 'groovyyoyo'
        return 'roygbvroygbvroygbv'
        #return 'rybryb'
        #return 'vrvbvg'
    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n').pop()


# Read      1307
# Plan      1309
# Code      1320
# Solved    1328


# red       0
# orange    1
# yellow    2
# green     3
# blue      4
# violet    5


# Part 1

# The furthest hop is moving 6 to the next index of current color.

# Given the current color c and a target color t,
# if (mod c) < (mod t): (mod t) - (mod c)
# elif c == t: 6
# elif (mod t) < (mod c): 6 - (mod c) + (mod t)


# Part 2

# count ops in program
# for a given c, find furthest t
# decrement counts[t]
# steps = f(c, t)
# total += steps

# What does "get furthest available target" mean?
# << thinking math >>
# Just manually create the arrays for so few values.


def get_furthest_available(counts, current):
    all_cycles = {
        'r': 'rvbgyo',
        'o': 'orvbgy',
        'y': 'yorvbg',
        'g': 'gyorvb',
        'b': 'bgyorv',
        'v': 'vbgyor'}
    for t in all_cycles[current]:
        if counts[t]:
            return t
    return 'x'


if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 2.2')
    target = os.environ.get('TARGET', 'SAMPLE')
    ops = load_data(target)

    counts = {
        'r': 0,
        'o': 0,
        'y': 0,
        'g': 0,
        'b': 0,
        'v': 0}
    for o in ops:
        if o not in counts:
            counts[o] = 0
        counts[o] += 1
    remaining_ops = len(ops)

    lookup = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5}

    total = 0
    c = 'r'
    while remaining_ops:
        t = get_furthest_available(counts, c)
        if t == 'x':
            print('__ ERROR with {} remaining ops'.format(remaining_ops))

        vc = lookup[c] % 6
        vt = lookup[t] % 6
        steps = 0
        if vc < vt:
            steps = vt - vc
        elif vt < vc:
            steps = 6 - vc + vt 
        else:
            steps = 6
        counts[t] -= 1
        remaining_ops -= 1
        c = t
        total += steps


    print('Moved {} total steps'.format(total))

