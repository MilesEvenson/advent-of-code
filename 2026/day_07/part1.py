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


# 12-07
# Read      0848
# Plan      1404 - 1424
# Plan      2036
# Code      2103
# I gotta sleep 2130
# 12-08
# Code      1134
# Solved    1214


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
    print('Day 7.1')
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
            pass
        elif nodes[nid]['type'] == T_OFFSET:
            anchor_coords = get_node_coords(nodes[nid]['refs'][0])
            node_x = anchor_coords[0] + nodes[nid]['offset'][0]
            node_y = anchor_coords[1] + nodes[nid]['offset'][1]
            nodes[nid]['coords'] = [node_x, node_y]
            return nodes[nid]['coords']
        else:
            raise ValueError(
                'Node {} has an unexpected node type ({})'.format(
                    nid, nodes[nid]['type']))

    shoords = get_node_coords('SHOVEL')

    print('The SHOVEL is at {}'.format(shoords))

