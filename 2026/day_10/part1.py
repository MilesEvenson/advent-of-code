import os

from collections import namedtuple
from pprint import PrettyPrinter

Point = namedtuple('Point', ['r', 'c'])

Move = namedtuple('Move', ['way', 'coords'])


def load_data(target):
    if target == 'SAMPLE':
        return [
            [
                '###################',
                '#@#...#@....#@....#',
                '#.#.#.#.###.#.#####',
                '#...#.#.#.#.#.#...#',
                '#.#####.#.#.#.#.#.#',
                '#....S#...#S#...#S#',
                '###################'],
            [
                '#########################',
                '#@..#.#@....#@..#.#@....#',
                '#.###.#.#####.#.#.#####.#',
                '#.....#.#...#.#.#.#.#...#',
                '#####.#.#.###.###.#.#.###',
                '#....S#....S#....S#....S#',
                '#########################'],
            [
                '#########################',
                '#@..#...#@....#.#@......#',
                '#.#.#.#.#.#####.#.#.#####',
                '#.#...#.#.#.....#.#.....#',
                '#.#######.#.###.#.#####.#',
                '#...#...#.#...#.#.#...#.#',
                '#.#.#.###.###.#.#.###.#.#',
                '#.#....S#.....#S#...#..S#',
                '#########################']]

    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    all_maps = []
    zone = []
    for rl in raw_lines.strip().split('\n'):
        if rl != '':
            zone.append(rl)
        else:
            all_maps.append(zone)
            zone = []

    return all_maps


# Read      0849
# Plan      0855
# Code      0935
# Pause     1045
# Debug     1100 (ugh, forgot to append final zone)
# Solved    1115


#    47424000 - too low
# 39267072000


# Quick review of all input zones shows that each robot
# is walled into its own sub-zone.
# Each robot can be processed independently($t least for part 1).

# - scan through grid cells until we
#     - end of zone -> break
#     - find a robot (@)
# - DFS paths from robot to shelter

#
# DFS
#

# Recursion
#
# Params
#   - list of preceding Moves
#   - current Point


# Return
#   - empty list [] if no path to Shelter exists ahead
#   - sequence of moves from current cell to reach shelter
#       - append to passed in sequence
#       - return full sequence


# Processing
#   - Shelter is adjacent
#       - return sequence
#   - 0 adjacent, unvisited path cells (dead end)
#       - return empty array to signal no good path
#   - 1+ adjacent, unvisited path cells

# For each adjacent cell
#   - path = dig
#   - if path populated
#       - if no known path
#           - set path
#       - if shorter than known path
#           - set path
#       - else - skip long path (implicit)
# return path (empty or populated)


def slug(coords):
    return '{}-{}'.format(coords.r, coords.c)


def wayfind(grid):
    pp = PrettyPrinter(indent=2)

    def get_adjacent_cells(coords):
        cells = []
        if 0 < coords.r:
            cells.append(Move('N', Point(coords.r-1, coords.c)))
        if coords.c < (len(grid[coords.r])-1):
            cells.append(Move('E', Point(coords.r, coords.c+1)))
        if coords.r < (len(grid)-1):
            cells.append(Move('S', Point(coords.r+1, coords.c)))
        if 0 < coords.c:
            cells.append(Move('W', Point(coords.r, coords.c-1)))
        return cells

    def dig(history):
        pad = ''.join(['  ' for _ in range(2 * len(history))])
        coords = history[-1].coords
        my_path = []
        visited = set([slug(s.coords) for s in history])
        cells = get_adjacent_cells(coords)
        for way, p in cells:
            key = slug(p)
            if grid[p.r][p.c] == 'S':
                my_path = history + [Move(way, p)]
                #   print('{}my_path to S: {}'.format(
                #       pad, ''.join([p.way for p in my_path])))
                # We know that each sub-zone has exactly 1 Shelter.
                # If it is adjance, there cannot be a shorter path
                # moving through another adjacent cell.
                break
            elif grid[p.r][p.c] == '.' and key not in visited:
                point_path = dig(history + [Move(way, p)])
                if len(point_path) and (
                    len(my_path) == 0 or len(point_path) < len(my_path)):
                    #print('{}  taking point_path'.format(pad))
                    #print('{}    [{}]'.format(pad, ''.join([p.way for p in point_path])))
                    #print('{}    [{}]'.format(pad, ''.join([p.way for p in my_path])))
                    my_path = point_path
            # else - we cannot visit the cell at Point p, simply continue
        #   print('{}returning my_path: [{}]'.format(
        #       pad, ''.join([p.way for p in my_path])))
        return my_path

    grid_paths = []
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == '@':
                #print('starting pathing from {}-{}'.format(r,c))
                path = dig([Move('_', Point(r, c))])
                #print('>>> [{}]'.format(''.join([p.way for p in path])))
                grid_paths.append((Point(r, c), path))
    return grid_paths



if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 10.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    all_maps = load_data(target)

    zone_sums = []
    for zone in all_maps:
        print('================================')
        print('processing zone')
        pp.pprint(zone)
        zone_paths = wayfind(zone)
        pp.pprint(zone_paths)
        zone_sums.append(sum([ (len(p[1])-1) for p in zone_paths]))

        pp.pprint(zone_sums)

    product = 1
    for idx, n in enumerate(zone_sums):
        product = product * n
        print('Zone {} has {} total steps'.format(idx, n))

    print('')
    print('Product of lengths: {}'.format(product))

