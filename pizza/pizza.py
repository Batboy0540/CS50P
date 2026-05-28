from tabulate import tabulate
import sys
import csv

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

filename = sys.argv[1]
try:
    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")
    with open(filename) as file:
        reader = csv.reader(file)
        table = list(reader)
        headers = table[0]
        rows = table[1:]
except FileNotFoundError:
    sys.exit("File does not exist")

print(tabulate(rows, headers=headers, tablefmt="grid"))