import argparse
import pyperclip

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()
FILENAME = args.filename

with open(FILENAME, 'r') as f:
    lines = f.readlines()

numbers = map(lambda x: int(x.replace('\n', '')), lines)
counters = {}
best = set() 
for x in numbers:
    try:
        counters[x] += 1
    except:
        counters[x] = 1
    if len(best) < 3:
        best.add((x, counters[x]))
    else:
        lowest = min(best, key = lambda n: n[1])
        if counters[x] > lowest[1] and x not in map(lambda x: x[0], best):
            best.remove(lowest)
            best.add((x, counters[x]))

out = 1
for y in best:
    out *= y[0]

print(f'Numbers with most occurences: {list(map(lambda x: x[0], best))}')
print(f'Product: {out}')
pyperclip.copy(f'{out}')
