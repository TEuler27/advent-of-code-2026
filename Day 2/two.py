import argparse
import pyperclip

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()
FILENAME = args.filename

with open(FILENAME, 'r') as f:
    programs = map(lambda x: x.replace('\n',''), f.readlines())

for program in programs:
    positions = 'roygbv'
    frequencies = {}
    for x in program:
        frequencies[x] = frequencies.get(x, 0) + 1
    steps = frequencies.get('r', 0) * 6 
    ordered_colors = positions[:0:-1]
    skipped = 0
    for color in ordered_colors:
        if frequencies.get(color, 0) == 0:
            skipped += 1
        else:
            steps += (frequencies[color] - 1)*6 + 5 - skipped
            skipped = 0

    print(f'Numbers of steps: {steps}')
    pyperclip.copy(f'{steps}')
