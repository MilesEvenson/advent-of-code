import os

from math import ceil
from math import floor


def load_data(target):
    if target == 'SAMPLE':
        return [
            'L68',
            'L30',
            'R48',
            'L5',
            'R60',
            'L55',
            'L1',
            'L99',
            'R14',
            'L82',
        ]
    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n')


# 2579, low
# 3145, low
# 5906, ???
# 6741, ???
# 6008, ???
# 6623, correct
if __name__ == '__main__':
    print('Day 1.2')
    target = os.environ.get('TARGET', 'SAMPLE')
    lines = load_data(target)

    CAP = 100

    zeroes_passed = 0

    idx = 50
    for move in lines:
        ticks = int(move[1:])

        if move[0] == 'L':
            if idx <= ticks:
                zeroes_passed += abs(ceil((idx - ticks) / CAP))
                if 0 < idx:
                    zeroes_passed += 1
            idx = (idx - ticks) % CAP
        elif move[0] == 'R':
            if CAP <= idx + ticks:
                zeroes_passed += floor((idx + ticks) / CAP)
            idx = (idx + ticks) % CAP
        else:
            print(f'Unknown turn direction {move[0]}')

    print(f'Passed zero {zeroes_passed} times')

