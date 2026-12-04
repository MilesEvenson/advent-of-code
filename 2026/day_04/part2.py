import os

from pprint import PrettyPrinter


def load_data(target):
    if target == 'SAMPLE':
        return [
            'rro??',
            '?g',
            '?g???',
            '??r?????',
            '??g?',
            '??',
            'yy?v?o',
            '???v',
            'b?g??',
            '?y??v?or',
            '????r?o',
            '??',
            '?????',
            '?r??v?r']

    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n')


# Read      1015
# Plan      1016
# Code      1017
# Solved    1022


# How much planning do I need here?
# Trying removing newlines and letting it rip.



def does_candidate_match(super, sub):
    chars = list(sub)
    chunk_start = 0
    while chunk_start < len(super):
        scan = 0
        while scan < len(chars):
            if chunk_start + scan  == len(super):
                # We have successfully reached the end
                # of the super string without any conflicts.
                print('    working substring: {}'.format(''.join(chars)))
                return True
            elif chars[scan] != '?' and super[chunk_start + scan] != '?' \
                and super[chunk_start + scan] != chars[scan]:
                # Critical conflict
                return False
            elif chars[scan] == '?' and super[chunk_start + scan] != '?':
                # Merge defined char from superstring into charsstring
                chars[scan] = super[chunk_start + scan]
            # Remaining scenarios that require no action:
            # - both strings have '?' at current index
            # - superstring has '?' at current index
            # - both strings have same defined char at current index
            scan += 1
        chunk_start += len(chars)
    print('    working substring: {}'.format(''.join(chars)))
    return True


def repair_barcode(line):
    print('Will repair barcode: {}'.format(line))
    idx = 0
    while idx < len(line):
        sub = line[:idx+1]
        if does_candidate_match(line, sub):
            return sub
        idx += 1
    print('    No repair found. Returning full line.')
    return line


if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 4.2')
    target = os.environ.get('TARGET', 'SAMPLE')
    data = load_data(target)

    total = 0

    big_code = ''.join(data)
    solve = repair_barcode(big_code)
    print('repair returned {} for line {}'.format(solve, big_code))
    total += len(solve)

    print('')
    print('Total chars: {}'.format(total))


