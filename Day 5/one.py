import argparse
import pyperclip
from itertools import product
import re

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()
FILENAME = args.filename

with open(FILENAME, 'r') as f:
    instructions = f.read().replace('\n','').split(' ')

def operation(value, op):
    if 'oct' in op:
        return int(format(value, 'o'))
    elif '*' in op:
        return value * int(re.search(r'\[\*([0-9]*)\]', op).group(1))
    elif '/' in op:
        return value // int(re.search(r'\[/([0-9]*)\]', op).group(1))
    elif '-' in op:
        value = str(value)
        old = re.search(r'\[([0-9])->([0-9])\]', op).group(1)
        new = re.search(r'\[([0-9])->([0-9])\]', op).group(2)
        value = value.replace(old, new)
        return int(value)
    elif 'b' in op:
        value = str(value)
        if len(value) == 1:
            return 0
        else:
            return int(value[:len(value)-1])
    else:
        ad = re.search(r'\[([0-9])\]', op).group(1)
        value = str(value)
        if value == '0':
            return int(ad)
        else:
            return int(value + ad)

numbers = set([0])
total = 0
for i in range(3):
    for x in product(instructions, repeat=i + 1):
        final = 0
        for op in x:
            final = operation(final, op)
        if final not in numbers:
            numbers.add(final)
            total += final


print(f'Total of available numbers: {total}')
pyperclip.copy(f'{total}')
