"""
Convert a grid diagram into a knot diagram, monotonically simplify as far as
possible, and print the Regina knot/link signature for the resulting diagram.

The knot/link signature will be 2nd-generation whenever this script is run
using a sufficiently new version of Regina to support these. Otherwise, this
script automatically falls back on 1st-generation signatures.
"""
import sys
from regina import *
from grid.diagram2grid import gridToPD
from simplify import simplifyMonotonic


def parseGridCoords(string):
    """
    Parses the given string representation of grid diagram coordinates into a
    Python list containing the same coordinate data.
    """
    coordStrings = string.split("; ")
    coords = []
    for c in coordStrings:
        assert c[0] == "("
        assert c[-1] == ")"
        coords.append( tuple( int(i) for i in c[1:-1].split(",") ) )
    return coords


if __name__ == "__main__":
    RandomEngine.reseedWithHardware()
    coords = parseGridCoords( sys.argv[1] )
    knot = Link.fromPD( gridToPD(coords) )
    print( f"Size: {knot.size()}" )
    for _ in range(2):
        simp = simplifyMonotonic(knot)
        if simp is not None:
            knot = simp
        print( f"Size: {knot.size()}" )
    try:
        gen2sig = knot.neoSig()
    except AttributeError:
        print( "1st-generation knot/link signature:" )
        print( knot.knotSig() )
    else:
        print( "2nd-generation knot/link signature:" )
        print(gen2sig)
