import os

from pprint import PrettyPrinter


T_BETWEEN = 'BETWEEN'
T_EXACT = 'EXACT'
T_OFFSET = 'OFFSET'


def load_data(target):
    if target == 'SAMPLE':
        return [
            'A is at 10606,13707',
            'B is +17,-161 from A',
            'C is -91,+60 from D',
            'E is at 10379,13888',
            'G is +0,-0 from H',
            'SHOVEL is between F and C',
            'F is at 9960,13817',
            'D is between E and B']

    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n')


# Read      1217
# Plan      1217
# Pause     1326 - wrong avenue of attack (duh)
# Code      ?
# Solved    ?


# Each node falls in one of three categories:
#   - defined coords (i.e. a leaf node)
#   - offset from single node
#   - between two nodes

# In both the sample and FULL data, SHOVEL is "between FOO and BAR"
# I think better to fully parse up front, verify that logic,
# then build the dependency tree from SHOVEL.

# So each node in our graph has a shape like:
# - id
# - type: (EXACT|OFFSET|BETWEEN)
# - refs: []
#   - EXACT has empty list
#   - OFFSET has exactly one ID
#   - BETWEEN has exactly two IDs
# - coords
#   - to be set later

# Then we recursion through the tree,
# determining coords from the leaf nodes "up" to our root node (SHOVEL).

#
# PART 2
#

# This is just passing 'X' as the target node?
# Maybe?
# The 'X' node in my FULL input references node 'MWK',
# But my FULL input does not contain a definition for 'MWK'.
# I guess the 'X' node is misdirection?
# Maybe nodes are arranged in a large X with one node in the middle?
# Then I need to define coords for all nodes and then plot them?
# So then loop over every key in Nodes and build the grid

# Wrote a big ol' file. The nodes do not form a large X.
# Looking for hints on Reddit.
# This is helpful:
#   https://www.reddit.com/r/adventofcode/comments/1yevvo9/2026_day_7_part_2_input_bug_or_im_dumb/
# This is an excellent increase in challenge, but I don't want to do it right now.


def parse_line(raw_line):
    # Split on ' is '
    #print('parsing line: {}'.format(raw_line))
    [nid, words] = raw_line.split(' is ')
    if words.find('between ') == 0:
        refs = words[8:].split(' and ')
        return {
            'coords': [],
            'id': nid,
            'raw': raw_line,
            'refs': refs,
            'type': T_BETWEEN}
    elif words.find('at ') == 0:
        [_, raw_coords] = words.split(' ')
        coords = [int(s) for s in raw_coords.split(',')]
        return {
            'coords': coords,
            'id': nid,
            'raw': raw_line,
            'refs': [],
            'type': T_EXACT}
    elif words.find(' from ') != -1:
        # elif chunks[1] contains ' from '
        [raw_coords, anchor] = words.split(' from ')
        offset = [int(s) for s in raw_coords.split(',')]
        return {
            'coords': [],
            'id': nid,
            'offset': offset,
            'raw': raw_line,
            'refs': [anchor],
            'type': T_OFFSET}
    else:
        # else: raise error
        raise ValueError('Unable to parse raw line ({})'.format(raw_line))


def parse_nodes(raw_lines):
    lookup = {}
    for line in raw_lines:
        node = parse_line(line)
        lookup[node['id']] = node
    return lookup


if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 7.2')
    target = os.environ.get('TARGET', 'SAMPLE')
    raw_lines = load_data(target)

    nodes = parse_nodes(raw_lines)
    #pp.pprint(nodes)

    def get_node_coords(nid):
        # if nodes[nid][coords]
        #   return coords
        # if EXACT
        #   return coords
        # elif OFFSET
        #   ref_coords = get_node_coords(nodes[nid]['refs'][0])
        #   my_coords = """simple math"""
        #   nodes[nid]['coords'] = my_coords
        #   return my_coords
        # elif BETWEEN
        #   ref_coords_a = refs[0]
        #   ref_coords_b = refs[1]
        #   my_coords = """simple math"""
        #   nodes[nid]['coords'] = my_coords
        #   return my_coords
        # else:
        #   raise

        if nodes[nid]['coords']:
            return nodes[nid]['coords']
        elif nodes[nid]['type'] == T_BETWEEN:
            nodes[nid]['connected'] = True
            if nodes[nid]['refs'][0] not in nodes \
                or nodes[nid]['refs'][1] not in nodes:
                nodes[nid]['coords'] = [0,0]
                nodes[nid]['connected'] = False
                return [0,0]
            ref_a_coords = get_node_coords(nodes[nid]['refs'][0])
            ref_b_coords = get_node_coords(nodes[nid]['refs'][1])
            x_range = [
                min(ref_a_coords[0], ref_b_coords[0]),
                max(ref_a_coords[0], ref_b_coords[0])]
            x_delta = (x_range[1] - x_range[0])
            x_mid = int(x_delta / 2)
            y_range = [
                min(ref_a_coords[1], ref_b_coords[1]),
                max(ref_a_coords[1], ref_b_coords[1])]
            y_delta = (y_range[1] - y_range[0])
            y_mid = int(y_delta / 2)
            nodes[nid]['coords'] = [
                x_range[0] + x_mid,
                y_range[0] + y_mid]
            return nodes[nid]['coords']
        elif nodes[nid]['type'] == T_OFFSET:
            nodes[nid]['connected'] = True
            if nodes[nid]['refs'][0] not in nodes:
                nodes[nid]['coords'] = [0,0]
                nodes[nid]['connected'] = False
                return [0,0]
            anchor_coords = get_node_coords(nodes[nid]['refs'][0])
            node_x = anchor_coords[0] + nodes[nid]['offset'][0]
            node_y = anchor_coords[1] + nodes[nid]['offset'][1]
            nodes[nid]['coords'] = [node_x, node_y]
            return nodes[nid]['coords']
        else:
            raise ValueError(
                'Node {} has an unexpected node type ({})'.format(
                    nid, nodes[nid]['type']))

    x_min = 0
    x_max = 0
    y_min = 0
    y_max = 0
    # for nid in nodes
    #   if not coords
    #       coords = get coords
    #       update min and max values
    for nid, node in nodes.items():
        coords = []
        if node['coords']:
            coords = node['coords']
            print('Node {} has coords {}, {}'.format(
                nid, coords[0], coords[1]))
        else:
            coords = get_node_coords(nid)
            print('Node {} got resolved coords {}, {}'.format(
                nid, coords[0], coords[1]))
        x_min = min(x_min, coords[0])
        x_max = max(x_max, coords[0])
        y_min = min(y_min, coords[1])
        y_max = max(y_max, coords[1])
        print('    updated ranges:')
        print('      x range: {}, {}'.format(x_min, x_max))
        print('      y range: {}, {}'.format(y_min, y_max))

    print('x range: {}, {}'.format(x_min, x_max))
    print('y range: {}, {}'.format(y_min, y_max))

    x_offset = abs(min(0, x_min))
    y_offset = abs(min(0, y_min))

    print('offsets: {}, {}'.format(x_offset, y_offset))

    # init full grid (ugh)
    grid = [[' ' for y in range(1 + y_max + y_offset)] \
        for x in range(1 + x_max + x_offset)]

    print('grid is {} by {}, including offsets'.format(
        len(grid), len(grid[0])))

    print('big dumb grid initialized')

    # for nid in nodes
    #   place coords in grid
    for nid, node in nodes.items():
        if not node.get('connected', True):
            continue
        shifted_x = node['coords'][0] + x_offset
        shifted_y = node['coords'][1] + y_offset
        print('Node {} has shifted coords [{}, {}]'.format(
              nid, shifted_x, shifted_y))
        grid[shifted_x][shifted_y] = nid[0]

    with open('grid.txt', 'w+') as fwh:
        for row in grid:
            print(''.join(row), file=fwh)

    print('The "big X" is centered at {}'.format('???'))

