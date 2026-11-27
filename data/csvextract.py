"""
Extract a column of data from a CSV file, and print to stdout.

This script accepts a file name together with a column name as input. If no
column name is given, then this script simply prints all available column
names.
"""
from csv import DictReader
import sys


def _printColumnNames(row):
    print( "Available columns:" )
    for avail in row.keys():
        print( f"    {avail}" )
    return


if __name__ == "__main__":
    filepath = sys.argv[1]
    noColumn = False
    try:
        key = sys.argv[2]
    except IndexError:
        noColumn = True
    with open(filepath, newline='') as csvfile:
        reader = DictReader(csvfile)
        for i, row in enumerate(reader):
            try:
                data = row[key]
            except KeyError:
                print( f"Column '{key}' not available!" )
                noColumn = True
            else:
                if data:
                    print( f"#{i+1}: {data}" )
            finally:
                if noColumn:
                    _printColumnNames(row)
                    sys.exit()
