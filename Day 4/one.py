import argparse
import pyperclip

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()
FILENAME = args.filename

COLORS = 'roygbv'

with open(FILENAME, 'r') as f:
    barcodes = map(lambda x: x.replace('\n',''), f.readlines())

def is_period(period, barcode):
    l = len(period)
    for i, x in enumerate(barcode):
        if x == '?':
            pass
        else:
            if x != period[i % l]:
                return False
    return True
                

def minimum_period(barcode, start = '', pos = 0):
    x = barcode[pos]
    if x == '?':
        minimum = len(barcode)
        for color in COLORS:
            if is_period(start + color, barcode):
                if minimum > len(start) + 1:
                    minimum = len(start) + 1
            else:
                this_minimum = minimum_period(barcode, start + color, pos + 1)
                if minimum > this_minimum:
                    minimum = this_minimum
        return minimum
    else:
        if is_period(start + x, barcode):
            return len(start) + 1
        else:
            return minimum_period(barcode, start + x, pos + 1)

total = 0
for barcode in barcodes:
    total += minimum_period(barcode)


print(f'Total instructions: {total}')
pyperclip.copy(f'{total}')
