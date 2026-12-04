import os

from pprint import PrettyPrinter


def load_data(target):
    if target == 'SAMPLE':
        return [
            { 'code': 'rgbrgbrgbr', 'ops': 3 },
            { 'code': '?rv',        'ops': 2 },
            { 'code': 'o??v???y',   'ops': 5 },
            { 'code': '??bg?v??',   'ops': 4 },
            { 'code': '??b?????',   'ops': 1 },
            { 'code': '???',        'ops': 1 }]

    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n')


# Read      0852
# Plan      0900
# Code      0920
# Solved    1000

# What do I care about?
# - identify a substring
# - check if a candidate substring can be repeated into a superstring
# - write super chars into substring
# - grow candidate substring to encompass super chars
 

# What does the flow look like?
#
# - scan forward until we find a defined char
#   - Special case: super is entirely '?' -> substring is 'r'
# - walk forward in N-char chunks (N = length of substring)
#   - scan super chunk
#       - if defined conflict -> break
#       - if match -> continue
#       - merge super chars onto '?' in substring
#   - if no conflicts
#       - fill in remaining substring '?'
#       - count len(sub)
#   - else
#       - grow candidate substring by 1 char
#           - eventually we have to pay for the whole string

# 0950
# I didn't think about how to simplify '??b' to just 'b'.
# Maybe relax the "scan forward until we find a defined char"?
# Just start with a 1-char substring and trust the algorithm.
# Hopefully lets me drop the awkward all_wildcards flag.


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
    print('Day 4.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    data = load_data(target)

    total = 0

    if target == 'SAMPLE':
        for rec in data:
            solve = repair_barcode(rec['code'])
            print('repair returned len {}, expected len {}'.format(
                len(solve), rec['ops']))
            total += len(solve)
    elif target == 'FULL':
        for line in data:
            solve = repair_barcode(line)
            print('repair returned {} for line {}'.format(solve, line))
            total += len(solve)

    print('')
    print('Total chars: {}'.format(total))


