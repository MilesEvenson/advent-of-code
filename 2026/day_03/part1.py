import os

from pprint import PrettyPrinter


def load_data(target):
    if target == 'SAMPLE':
        return [
            {
                'count': 1,
                'grid': [
                    '#...#',
                    '.....',
                    '.....',
                    '.....',
                    '#...#']},
            {
                'count': 1,
                'grid': [
                    '.#..#',
                    '.....',
                    '.....',
                    '.#..#',
                    '.....']},
            {
                'count': 1,
                'grid': [
                    '.....',
                    '.....',
                    '.##..',
                    '.##..',
                    '.....']},
            {
                'count': 1,
                'grid': [
                    '#.###',
                    '.##.#',
                    '##.##',
                    '.#.#.',
                    '.##.#']},


            {
                'count': 2,
                'grid': [
                    '#..#',
                    '.##.',
                    '.##.',
                    '#..#']},
            {
                'count': 2,
                'grid': [
                    '#...#',
                    '.....',
                    '..#.#',
                    '.....',
                    '#.#.#']},
            {
                'count': 2,
                'grid': [
                    '#...#..',
                    '.......',
                    '..#...#',
                    '.......',
                    '#...#..',
                    '.......',
                    '..#...#']},
            {
                'count': 2,
                'grid': [
                    '.##..',
                    '.##.#',
                    '.....',
                    '#.##.',
                    '..##.']},


            {
                'count': 5,
                'grid': [
                    '#.#.#',
                    '.....',
                    '#.#.#',
                    '.....',
                    '#.#.#']},

            {
                'count': 30,
                'grid': [
                    '#####',
                    '#####',
                    '#####',
                    '#####',
                    '#####']},
        ]
    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n')


# Read      0916
# Plan      0918
# Configure test data 0921
# Plan      0931
# Code      0936
# Pause     0946
# Code      1051
# Debug     1054 (was bad coordinate reference that only broke in full dataset)
# Solved    1106

# Attempts
# - 668 (too high)
# - 327

# What does brute force look like?
#   - given a candidate Top Left Corner
#   - build list of a candidate coords
#   - for each candidate tuple
#       - if all four coods is #
#           - add to set of squares
#   - return size of set

# Tempting to existence check "seen" before checking
# grid values at coords, but checking the grid is cheap,
# so just let "seen" handle dupes.


def get_coords_for_all_squares(xtl, ytl, x_max, y_max):
    tups = []
    xbr = xtl + 1
    ybr = ytl + 1
    while xbr <= x_max and ybr <= y_max:
        # get TR
        xtr = xbr
        ytr = ytl
        # get BL
        xbl = xtl
        ybl = ybr
        tups.append((
            (xtl, ytl), (xtr, ytr),
            (xbl, ybl), (xbr, ybr),
        ))
        xbr += 1
        ybr += 1
    return tups


def tups2str(tups):
    return '( ({},{}), ({},{}), ({},{}), ({},{}) )'.format(
        tups[0][0], tups[0][1],
        tups[1][0], tups[1][1],
        tups[2][0], tups[2][1],
        tups[3][0], tups[3][1])



if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 3.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    data = load_data(target)

    seen = 0
    coords_seen = set([])

    if target == 'SAMPLE':
        #pp.pprint(data)
        for scenario in data:
            seen = 0
            grid = scenario['grid']
            pp.pprint(grid)
            for xtl in range(len(grid[0])):
                for ytl in range(len(grid)):
                    if grid[xtl][ytl] != '#':
                        continue
                    tups = get_coords_for_all_squares(
                        xtl, ytl, len(grid[0]) - 1, len(grid) - 1)
                    #pp.pprint(tups)
                    for coords in tups:
                        if grid[coords[0][0]][coords[0][1]] == '#' \
                            and grid[coords[1][0]][coords[1][1]] == '#' \
                            and grid[coords[2][0]][coords[2][1]] == '#' \
                            and grid[coords[3][0]][coords[3][1]] == '#':
                            seen += 1
                            coords_seen.add(tups2str(coords))
                    print('===> saw {} squares'.format(seen))
    elif target == 'FULL':
        seen = 0
        for xtl in range(len(data[0])):
            for ytl in range(len(data)):
                if data[xtl][ytl] != '#':
                    continue
                tups = get_coords_for_all_squares(
                    xtl, ytl, len(data[0]) - 1, len(data) - 1)
                #pp.pprint(tups)
                for coords in tups:
                    if data[coords[0][0]][coords[0][1]] == '#' \
                        and data[coords[1][0]][coords[1][1]] == '#' \
                        and data[coords[2][0]][coords[2][1]] == '#' \
                        and data[coords[3][0]][coords[3][1]] == '#':
                        str_coords = tups2str(coords)
                        if str_coords in coords_seen:
                            print('      already seen coords {}'.format(str_coords))
                        else:
                            seen += 1
                            coords_seen.add(str_coords)
                            print('    {}'.format(str_coords))
                #print('===> saw {} squares'.format(seen))

    #pp.pprint(coords_seen)

    print('Counted {} squares, stored {} coord sets'.format(seen, len(coords_seen)))


