import os

from math import floor
from pprint import PrettyPrinter


def load_data(target):
    if target == 'SAMPLE':
        # Expected sum: 4268
        return [
            '7-8',
            '6-9,8',
            '1-4,6',
            '5-7,6,2',
            '9-2,4',
            '3-1',
            '8-3']

    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n')


# Read      0710
# Plan      0715 - 0722
# much incremental programming and debugging throughout the morning
# Solved    1347


# Build graph dict
# Identify
# - Corners (2 edge)
# - Sides (3 edge)
# - Inners (4 edge)
# 
# Is it worth building one (all?) edge first?
# Start at any corner and fill from there?
# - Start at arb corner
# - build out its two sides
# - Initialize lists for grid
# - Fill two sides
# - Fill in row by row
# - Read middle cell


if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 6.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    data = load_data(target)

    graph = {}

    for line in data:
        [nid, raw_edges] = line.split('-')
        edge_ids = raw_edges.split(',')
        if nid not in graph:
            graph[nid] = set([])
        for eid in edge_ids:
            graph[nid].add(eid)
            if eid not in graph:
                graph[eid] = set([])
            graph[eid].add(nid)

    #pp.pprint(graph)

    # build node type dicts
    corners = set([])
    sides = set([])
    inners = set([])
    for [nid, edge_ids] in graph.items():
        if len(edge_ids) == 2:
            corners.add(nid)
        elif len(edge_ids) == 3:
            sides.add(nid)
        elif len(edge_ids) == 4:
            inners.add(nid)
        else:
            raise RuntimeError(
                'Node {} has invalid number of edges: {}'.format(
                    nid, edge_ids))

    #print('node type dicts')
    #pp.pprint(corners)
    #pp.pprint(sides)
    #pp.pprint(inners)

    # build out in both directions from arbitrary corner cid
    # Use min/max IDs to ensure we build the same way each run
    cid = min(list(corners))
    print('will start at corner {}'.format(cid))
    left_side = [cid, min(list(graph[cid]))]
    right_side = [cid, max(list(graph[cid]))]
    #print('initial left, right sides')
    #pp.pprint(left_side)
    #pp.pprint(right_side)
    nid = left_side[-1]
    while True:
        side_ids = (graph[nid] & sides) - set(left_side) 
        corner_ids = (graph[nid] & corners)
        if side_ids:
            nid = side_ids.pop()
            left_side.append(nid)
        elif corner_ids:
            nid = (corner_ids - set(left_side)).pop()
            left_side.append(nid)
            break
        else:
            raise RuntimeError(
                'Node {} does not have a side or a corner neighbor {}'.format(
                           nid, graph[nid]))

    # Lazy copypasta :(
    nid = right_side[-1]
    while True:
        side_ids = (graph[nid] & sides) - set(right_side) 
        corner_ids = (graph[nid] & corners)
        if side_ids:
            nid = side_ids.pop()
            right_side.append(nid)
        elif corner_ids:
            nid = (corner_ids - set(right_side)).pop()
            right_side.append(nid)
            break
        else:
            raise RuntimeError(
                'Node {} does not have a side or a corner neighbor {}'.format(
                           nid, graph[nid]))
    #print('left and right sides')
    #pp.pprint(left_side)
    #pp.pprint(right_side)

    # Hacky, but hopefully works
    placed = set(right_side)
    # initialize grid
    grid = [right_side]
    left_side.pop(0)
    # fill in grid
    prev_row = 0
    row = 1
    for base_id in left_side:
        grid.append([base_id])
        placed.add(base_id)
        col = 1
        prev_id = base_id
        while col < len(grid[prev_row]):
            cross_id = grid[prev_row][col]
            nid = ((graph[prev_id] & graph[cross_id]) - placed).pop()
            grid[row].append(nid)
            placed.add(nid)
            prev_id = nid
            col += 1
        prev_row = row
        row += 1

    # determine mid coords
    #print('grid is {} x {}'.format(len(grid), len(grid[0])))
    mid_row = floor(len(grid) / 2)
    mid_col = floor(len(grid[0]) / 2)
    #print('mid coords ({}, {})'.format(mid_row, mid_col))

    # output mid cell id

    print('Middle ID: {}'.format(grid[mid_row][mid_col]))

