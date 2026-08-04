"""
Writes PD codes to tsv files for Knoodle.
"""
from sys import argv
from csv import writer
from regina import *


if __name__ == "__main__":
    knotSig = argv[1]
    reginaLink = Link.fromSig(knotSig)
    pdData = reginaLink.pdData()

    # Need to adjust the PD code to be 0-indexed.
    shiftedPD = []
    for crossing in pdData:
        shiftedPD.append( [ k - 1 for k in crossing ] )
    filepath = argv[2]
    with open( filepath, 'x', newline='', encoding='utf-8' ) as pdFile:
        writer( pdFile, delimiter='\t' ).writerows(shiftedPD)
