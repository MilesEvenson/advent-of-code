import os

from operator import itemgetter
from pprint import PrettyPrinter


def load_data(target):
    if target == 'SAMPLE':
        return [
            57,
            57,
            55,
            57,
            76,
            78,
            57,
            45,
            43,
            78,
            43,
            76,
            43,
            78,
            57,
            45,
            57,
            76,
            43,
            43,
            76]
    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n')


# Read      1125
# Code      1131
# Solved    1151



if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 1.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    str_nums = load_data(target)


    counts = {}
    for s in str_nums:
        if not s in counts:
            counts[s] = 0
        counts[s] += 1

    #pp.pprint(counts)
    #sorted_counts = sorted(counts.items(), key=itemgetter(1), reverse=True)
    #pp.pprint(sorted_counts)

    print('Top 3 most common numbers: [{}, {}, {}]'.format(
        sorted_counts[0][0],
        sorted_counts[1][0],
        sorted_counts[2][0]))

    print('Final product: {}'.format(
        int(sorted_counts[0][0])
        * int(sorted_counts[1][0])
        * int(sorted_counts[2][0])))


