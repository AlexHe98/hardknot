"""
Writes GAU files for the Petronio-Zanellati KnotSolver.
"""
from sys import argv
from regina import *


if __name__ == "__main__":
    knotSig = argv[1]
    knot = Link.fromSig(knotSig)
    if knot.countComponents() != 1:
        raise ValueError( "Only knots allowed" )
    orientedGauss = knot.orientedGaussData()
    gauss = []
    indices = [0] * knot.size()
    for orientedToken in orientedGauss:
        token = int( orientedToken[0] + orientedToken[2:] )
        gauss.append(token)
        leftOrRight = orientedToken[1]
        if leftOrRight == ">":
            if token > 0:
                # Overcrossing.
                # Understrand goes from left to right (negative index).
                index = "-1"
            elif token < 0:
                # Undercrossing.
                # Overstrand goes from left to right (positive index).
                index = "1"
            else:
                raise AssertionError( "Crossing cannot be numbered 0" )
        elif leftOrRight == "<":
            if token > 0:
                # Overcrossing.
                # Understrand goes from right to left (positive index).
                index = "1"
            elif token < 0:
                # Undercrossing.
                # Overstrand goes from right to left (negative index).
                index = "-1"
            else:
                raise AssertionError( "Crossing cannot be numbered 0" )
        else:
            raise AssertionError( "Something went wrong" )

        # Either record the index, or (for sanity) check that the
        # already-written is correct.
        crossing = abs(token) - 1   # Adjust for Python's zero-indexing.
        if indices[crossing] == 0:
            indices[crossing] = index
        elif indices[crossing] != index:
            raise AssertionError( "Indices didn't match" )

    # Write to file.
    filepath = argv[2]
    with open( filepath, 'x', newline='\r\n' ) as newGauFile:
        newGauFile.write( "GaussCode={}\n".format(
            ",".join( [ str(i) for i in gauss ] ) ) )
        newGauFile.write( "Indices={}".format(
            ",".join(indices) ) )
