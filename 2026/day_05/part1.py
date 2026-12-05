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


# Read      1240
# Plan      1245
# Code      1255
# Solved    1335


# Initial naive idea: triple nested loop.
# We're only looking at 9*9*9 combos in the FULL input.
# I'll start with triple nested loop with the uneasy
# feeling that we'll need to recur deeper in part 2.

# So the substance here is operating on a list of integers
# that is sometimes a string (e.g. [A->B]) and sometimes
# a number (e.g. [/2].

# Again, small N, so it's reasonable to convert on demand.
# What is the canonical value?
# I think string will be easier for debugging?
# We'll see.

# Write a dedicated function for each op that takes a string
# and returns a string.

# Short list of ops, too. I'll just hardcode them in a
# too-long list of if/elif/elif/etc blocks.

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
    print('Day 5.1')
    target = os.environ.get('TARGET', 'SAMPLE')
    all_ops = load_data(target)

    result = {'0': '(no buttons pushed'}

    for raw_op_a in all_ops:
        print('----')
        val_base = '0'
        op_a = parse_op(raw_op_a)
        val_a = execute_op(op_a, val_base)
        print('OP A: {}'.format(raw_op_a))
        print('    val_a ({})'.format(val_a))
        result[val_a] = raw_op_a
        for raw_op_b in all_ops:
            op_b = parse_op(raw_op_b)
            val_b = execute_op(op_b, val_a)
            print('    OP B: {}'.format(raw_op_b))
            print('        val_b ({})'.format(val_b))
            result[val_b] = '{}{}'.format(raw_op_a, raw_op_b)
            for raw_op_c in all_ops:
                op_c = parse_op(raw_op_c)
                pp.pprint([raw_op_c, op_c, val_b])
                val_c = execute_op(op_c, val_b)
                print('        OP C: {}'.format(raw_op_c))
                print('            val_c ({})'.format(val_c))
                result[val_c] = '{}{}{}'.format(raw_op_a, raw_op_b, raw_op_c)

    pp.pprint(result)
    print('Able to generate {} distinct numbers'.format(len(result)))

    total = sum([int(s) for s in result.keys()])

    print('Sum of generated numbers: {}'.format(total))

