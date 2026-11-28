"""
Convert PD codes (listed in a file) into grid diagrams.

This script should be run from the top-level directory as Expe/PD_grid.

By default, it will not be able to resolve all imports if it is run from
within Expe/ as PD_grid.
"""
import sys
from typing import NamedTuple
from regina import *
import snappy
from spherogram.links.orthogonal import OrthogonalLinkDiagram
from Expe.fileman import ListToFile, PDFileToLists
from grid import formatGridDiagram, gridDiagramCoordinates


if __name__ == "__main__":
    filename = sys.argv[1]
    
    try:
        output_name = sys.argv[2]
    except IndexError:
        output_name = None
    
    l = PDFileToLists(filename)
    grid_list = [formatGridDiagram(gridDiagramCoordinates(snappy.Link(x))) for x in l]
    
    # Output
    if output_name is None:
        for x in grid_list:
            print(x)
        sys.exit()
    ListToFile(grid_list,output_name)

