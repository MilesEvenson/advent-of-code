import os

from math import floor
from pprint import PrettyPrinter


def load_data(target):
    raw_lines = [
        '11-22',
        '95-115',
        '998-1012',
        '1188511880-1188511890',
        '222220-222224',
        '1698522-1698528',
        '446443-446449',
        '38593856-38593862',
        '565653-565659',
        '824824821-824824827',
        '2121212118-2121212124']

    if target == 'FULL':
        filename = 'data.txt'
        filedir = os.path.dirname(os.path.abspath(__file__))
        filepath = '{}/{}'.format(filedir, filename)
        with open(filepath) as fh:
            raw_lines = fh.read().strip().split('\n')
    elif target == 'SIMPLE':
        raw_lines = [
            '50-82',
            '226375-287485']


    tups = []
    for rl in raw_lines:
        chunks = rl.split('-')
        tups.append((chunks[0], chunks[1]))

    return tups


def get_base(s):
    if len(s) % 2 == 1:
        return pow(10, floor(len(s) / 2))
    mid = floor(len(s) / 2)
    left = int(s[:mid])
    right = int(s[mid:])
    if left < right:
        return left + 1
    return left


def get_cap(s):
    if len(s) % 2 == 1:
        cap_len = floor((len(s)-1) / 2)
        return int(cap_len * '9')
    mid = floor(len(s) / 2)
    left = int(s[:mid])
    right = int(s[mid:])
    if left <= right:
        return left
    return left - 1


# 22275293709   low
# 30599400849   correct
if __name__ == '__main__':
    print('Day 2.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    lines = load_data(target)

    pp = PrettyPrinter(indent=2)

    bad_ids = {}
    for pair in lines:
        bad_ids[pair] = []
        (str_min, str_max) = pair

        i_base = get_base(str_min)
        i_cap = get_cap(str_max)
        print(f'{str_min} - {str_max}: {i_base} - {i_cap}')
        if i_cap < i_base:
            continue
        while i_base <= i_cap:
            bad_ids[pair].append(f'{i_base}{i_base}')
            i_base += 1

    total = 0
    for pair in bad_ids:
        print(pair)
        pp.pprint(bad_ids[pair])
        total += sum([int(s) for s in bad_ids[pair]])

    print(total)

