import argparse
import pyperclip
from itertools import combinations

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()
FILENAME = args.filename

with open(FILENAME, 'r') as f:
    lines = map(lambda x: x.replace('\n',''), f.readlines())

trees = set()
for i, line in enumerate(lines):
    for j, x in enumerate(line):
        if x == '#':
            trees.add((i, j))

tree_number = 0
pairs = combinations(trees, 2)
for pair in pairs:
    pair = sorted(pair, key = lambda x: x[1])
    if pair[0][1] == pair[1][1]:
        pair = sorted(pair, key = lambda x: -x[0])
    p, q = pair
    x = q[1] - p[1]
    y = q[0] - p[0]
    if (p[0] + x, p[1] - y) in trees and (p[0] + y + x, p[1] + x - y) in trees:
        tree_number += 1

print(f'Numbers of trees: {tree_number // 2}')
pyperclip.copy(f'{tree_number // 2}')
