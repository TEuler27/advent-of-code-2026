import argparse
import pyperclip

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()
FILENAME = args.filename

with open(FILENAME, 'r') as f:
    lines = map(lambda x: x.replace('\n',''), f.readlines())

trees = set()
for i, line in enumerate(lines):
    if i == 0:
        width = len(line)
    for j, x in enumerate(line):
        if x == '#':
            trees.add((i, j))

tree_number = 0
for i, j in trees:
    for k in range(j+1, width):
        if (i, k) in trees and (i + k - j, j) in trees and (i + k - j, k) in trees:
            tree_number += 1



print(f'Numbers of trees: {tree_number}')
pyperclip.copy(f'{tree_number}')
