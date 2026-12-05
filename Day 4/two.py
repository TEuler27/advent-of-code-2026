import argparse
import pyperclip

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()
FILENAME = args.filename

COLORS = 'roygbv'

with open(FILENAME, 'r') as f:
    barcodes = map(lambda x: x.replace('\n',''), f.readlines())
barcode = ''.join(barcodes)

def is_period(period, barcode):
    period = list(period)
    l = len(period)
    for i, x in enumerate(barcode):
        if x == '?':
            pass
        else:
            if period[i % l] == '?':
                period[i % l] = x
            else:
                if x != period[i % l]:
                    return False
    return True
                

def minimum_period(barcode):
    for i in range(len(barcode)):
        if is_period(barcode[:i+1], barcode):
            return i + 1

minimum = minimum_period(barcode)
print(f'Total instructions: {minimum}')
pyperclip.copy(f'{minimum}')
