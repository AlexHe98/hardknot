"""
Scratch work for grid diagrams.
"""
import sys
from regina import *
from grid import gridToPD
from simplify import simplifyMonotonic


def parseGridCoords(string):
    #TODO Document.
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
    print( knot.neoSig() )
