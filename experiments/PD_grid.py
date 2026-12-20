"""
Convert PD codes (listed in a file) into grid diagrams.

This script should be run from the top-level directory as
regina-python experiments/PD_grid.py

It will not be able to resolve all imports if it is run from within
experiments/ as PD_grid.py
"""
import sys
import snappy

# Make sure this script can find local modules.
from pathlib import Path
try:
    PARENT_DIR = str(Path(__file__).resolve().parents[1])
except NameError:
    pass
else:
    if PARENT_DIR not in sys.path:
        sys.path.insert(0, PARENT_DIR)
from ancil.fileman import sequenceToFile, PDFileToLists, iteratePDFile
from grid.diagram2grid import formatGridDiagram, gridDiagramCoordinates


def iterateFormattedGridDiagramsFromPDFile(filename):
    """
    Iterates through the PD codes in the given filename, converts them to
    grid diagrams, and yields the resulting formatted grid diagrams.
    """
    for pd in iteratePDFile(filename):
        yield formatGridDiagram( gridDiagramCoordinates( snappy.Link(pd) ) )
    return


if __name__ == "__main__":
    filename = sys.argv[1]
    try:
        output_name = sys.argv[2]
    except IndexError:
        output_name = None

    # Output
    gridIter = iterateFormattedGridDiagramsFromPDFile(filename)
    if output_name is None:
        for grid in gridIter:
            print(grid)
        sys.exit()
    sequenceToFile( gridIter, output_name )
