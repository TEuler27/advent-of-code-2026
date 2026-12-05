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

best = set()
sorted_numbers = sorted([(x, counters[x]) for x in counters.keys()], key = lambda x: x[1])
for y in sorted_numbers:
    best.add(y[0])
    if len(best) == 3:
        break

out = 1
for y in best:
    out *= y

print(f'Numbers with most occurences: {best}')
print(f'Product: {out}')
pyperclip.copy(f'{out}')
