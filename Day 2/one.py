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
    total_steps = 0
    actual = 0

    for x in program:
        next_pos = positions.find(x)
        steps = (next_pos - actual) % 6
        if steps == 0:
            total_steps += 6
        else:
            total_steps += steps
        actual = next_pos


    print(f'Numbers of steps: {total_steps}')
    pyperclip.copy(f'{total_steps}')
