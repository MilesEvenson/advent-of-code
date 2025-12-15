import os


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


if __name__ == '__main__':
    print('Day 1.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    lines = load_data(target)

    CAP = 100

    zeroes_hit = 0

    idx = 50
    for move in lines:
        sign = 1
        ticks = int(move[1:])
        if move[0] == 'L':
            sign = -1
        idx += (sign * ticks)
        idx = idx % CAP
        if idx == 0:
            zeroes_hit += 1

    print('hit zero {} times'.format(zeroes_hit))

