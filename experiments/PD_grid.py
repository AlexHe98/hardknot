"""
Convert PD codes (listed in a file) into grid diagrams.

This script should be run from the top-level directory as experiments/PD_grid.

By default, it will not be able to resolve all imports if it is run from
within experiments/ as PD_grid.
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
from aux.fileman import ListToFile, PDFileToLists
from grid import formatGridDiagram, gridDiagramCoordinates


if __name__ == "__main__":
    filename = sys.argv[1]

    
    try:
        output_name = sys.argv[2]
    except IndexError:
        output_name = None
    
    l = PDFileToLists(filename)
    #TODO Avoid loading everything into memory.
    grid_list = [formatGridDiagram(gridDiagramCoordinates(snappy.Link(x))) for x in l]
    
    # Output
    if output_name is None:
        for x in grid_list:
            print(x)
        sys.exit()
    ListToFile(grid_list,output_name)

