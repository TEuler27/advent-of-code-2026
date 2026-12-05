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
        new_value = format(value, 'o')
    elif '*' in op:
        new_value = str(value * int(re.search(r'\[\*([0-9]*)\]', op).group(1)))
    elif '/' in op:
        new_value = str(value // int(re.search(r'\[/([0-9]*)\]', op).group(1)))
    elif '-' in op:
        value = str(value)
        old = re.search(r'\[([0-9])->([0-9])\]', op).group(1)
        new = re.search(r'\[([0-9])->([0-9])\]', op).group(2)
        new_value = value.replace(old, new)
        return int(value)
    elif 'b' in op:
        value = str(value)
        if len(value) == 1:
            return 0
        else:
            new_value = value[:len(value)-1]
    else:
        ad = re.search(r'\[([0-9])\]', op).group(1)
        value = str(value)
        if value == '0':
            return int(ad)
        else:
            new_value = value + ad
    if len(new_value) > 4:
        return int(value)
    return int(new_value)

class Tree:
    def __init__(self, value = 0, childrens = []):
        self.childrens = childrens
        self.value = value
    
    def add_child(self, children):
        self.childrens.append(children)

    def set_value(self, value):
        self.value = value

    def unique_values(self):
        bottom = set([x.node_numbers() for x in self.childrens])
        return len(childrens) + bottom_lenght

def build_tree(tree, numbers = set([0])):
    for x in instructions:
        next_value = operation(node.value, x)
        if next_value not in numbers:
            numbers.add(next_value)
            tree = build_tree(Tree(next_value), numbers))

            tree.add_child(Tree(next_value))

numbers = set([0])
root = Tree()
node = root
while True:
    for x in instructions:
        next_value = operation(node.value, x)
    for x in product(instructions, repeat=i + 1):
        final = 0
        for op in x:
            final = operation(final, op)
        if final not in numbers:
            numbers.add(final)
            total += final
            new_value_seen = True
    i += 1
    if not new_value_seen:
        break
    new_value_seen = False

print(f'Total of available numbers: {total}')
pyperclip.copy(f'{total}')
