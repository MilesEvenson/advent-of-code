import os

from pprint import PrettyPrinter


def load_data(target):
    if target == 'SAMPLE':
        # Expected sum: 4268
        return [
            '[9]',
            '[*9]',
            '[/2]',
            '[1->9]',
            '[oct]',
            '[bksp]']
    elif target == 'FULL':
        return [
            '[9]',
            '[bksp]',
            '[*9]',
            '[/2]',
            '[*5]',
            '[oct]',
            '[1->9]',
            '[0->2]',
            '[3]']
    else:
        raise RuntimeError('Unknown target ({})'.format(target))

    filename = 'data.txt'

    filedir = os.path.dirname(os.path.abspath(__file__))
    filepath = '{}/{}'.format(filedir, filename)

    raw_lines = ''
    with open(filepath) as fh:
        raw_lines = fh.read()

    return raw_lines.strip().split('\n')


# Read      1348
# Plan      1400
# Code      1410
# Debug     1420 (incorrectly mutating initial "plan" value
# Solved    1436


# So we have to recur. What a surprise.
# No. Not recursion, just looping forever?
# Yeah, graph style.
# Start with ['0'] and loop until empty.
# Use result keys to track processed predecessor numbers.



def append(str_val, c):
    # check if zero
    if str_val == '0':
        return c
    return '{}{}'.format(str_val, c)


def multiply(str_val, n):
    if str_val == '0' or n == 0:
        return '0'
    return str(int(str_val) * n)


def divide(str_val, n):
    if str_val == '0':
        return '0'
    i = int(str_val)
    return str(int(i / n))


def replace(str_val, old, new): 
    return str_val.replace(old, new)


def to_octal(str_val):
    # to int
    # oct()
    # return s[2:]
    n = int(str_val)
    str_o = oct(n)
    return str_o[2:]


def backspace(str_val):
    # if one char -> return '0'
    # return s[:-1]
    if len(str_val) == 1:
        return '0'
    return str_val[:-1]


def parse_op(raw):
    if raw == '[3]':
        return ('append', '3')
    elif raw == '[9]':
        return ('append', '9')
    elif raw == '[*5]':
        return ('multiply', 5)
    elif raw == '[*9]':
        return ('multiply', 9)
    elif raw == '[/2]':
        return ('divide', 2)
    elif raw == '[0->2]':
        return ('replace', '0', '2')
    elif raw == '[1->9]':
        return ('replace', '1', '9')
    elif raw == '[bksp]':
        return ('backspace',)
    elif raw == '[oct]':
        return ('octal',)
    raise RuntimeError('Unkown op ({})'.format(raw))


def execute_op(tup, str_val):
    if len(tup) == 0:
        raise RuntimeError('Invalid empty op tuple')
    if tup[0] == 'append':
        return append(str_val, tup[1])
    elif tup[0] == 'multiply':
        return multiply(str_val, tup[1])
    elif tup[0] == 'divide':
        return divide(str_val, tup[1])
    elif tup[0] == 'replace':
        return replace(str_val, tup[1], tup[2])
    elif tup[0] == 'backspace':
        return backspace(str_val)
    elif tup[0] == 'octal':
        return to_octal(str_val)
    pp = PrettyPrinter(indent=2)
    pp.pprint(tup)
    raise RuntimeError('Unknown op code ({})'.format(tup[0]))


if __name__ == '__main__':
    pp = PrettyPrinter(indent=2)
    print('Day 5.2')
    target = os.environ.get('TARGET', 'SAMPLE')
    all_ops = load_data(target)

    vals = [('0', [])]
    generated = {}

    while vals:
        #pp.pprint(vals)
        #pp.pprint(generated)
        [base, plan] = vals.pop(0)
        print('----')
        print('base ({}) with plan: {}'.format(base, plan))
        for raw_op in all_ops:
            op = parse_op(raw_op)
            result = execute_op(op, base)
            if base == result:
                print('    op {} yielded {} -> SKIP'.format(raw_op, result))
                continue
            next_val = result
            if 4 < len(next_val):
                print('    op {} yielded overflow result {} -> keeping base'.format(raw_op, result))
                next_val = base
            if next_val not in generated:
                print('    appending raw_op {} to plan {}'.format(raw_op, plan))
                next_plan = plan + [raw_op]
                generated[next_val] = next_plan
                vals.append((next_val, next_plan))
            else:
                print('    already seen result {} -> no action'.format(result))

    pp.pprint(generated)
    print('Able to generate {} distinct numbers'.format(len(generated)))

    total = sum([int(s) for s in generated.keys()])

    print('Sum of generated numbers: {}'.format(total))

