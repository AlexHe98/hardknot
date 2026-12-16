"""
Writes PD codes to tsv files for Knoodle.
"""
from csv import writer
from sys import argv
from regina import *


def writeKnoodlePD(pdData, file):
    """
    Converts the given PD data into Knoodle's tab-separated format.

    The given pdData should be a PD code encoded as a list of lists, as used
    by Regina and SnapPy. The converted PD code will be written to the given
    file.
    """
    # Knoodle uses 0-indexed PD codes.
    writer( file, delimiter='\t' ).writerows(
            [ [ strand - 1 for strand in crossing ]
             for crossing in pdData ] )
    file.flush()
    return


if __name__ == "__main__":
    knotSig = argv[1]
    reginaLink = Link.fromSig(knotSig)
    filepath = argv[2]
    with open( filepath, 'x', newline='', encoding='utf-8' ) as pdFile:
        writeKnoodlePD( reginaLink.pdData(), pdFile )
