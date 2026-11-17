"""
Convert a collection of PD codes to Regina knot signatures.

This script accepts the path to a CSV file as input. This CSV must have a
"pd_code" column.
"""
import sys
from csv import DictReader
from regina import *


def _printColumnNames(row):
    print( "Available columns:" )
    for avail in row.keys():
        print( f"    {avail}" )
    return


if __name__ == "__main__":
    filepath = sys.argv[1]
    KEY = "pd_code"
    with open(filepath, newline='') as csvfile:
        reader = DictReader(csvfile)
        for i, row in enumerate(reader):
            try:
                pd = row[KEY]
            except KeyError:
                print( f"Column '{KEY}' not available!" )
                sys.exit()
            else:
                knot = Link.fromPD(pd)
                print( knot.knotSig() )
