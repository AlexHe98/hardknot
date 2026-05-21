"""
Randomise a given triangulation.
"""
import sys
from regina import *


if __name__ == "__main__":
    sig = sys.argv[1]
    tri = Triangulation3(sig)
    RandomEngine.reseedWithHardware()
    max23 = 8
    alwaysModify = True

    # This requires a sufficiently bleeding-edge version of Regina that
    # already supports Triangulation3.simplifyUpDown().
    tri.simplifyUpDown( max23, alwaysModify )

    # Print to stderr so that we can suppress any experimental output from
    # simplifyUpDown().
    print( tri.isoSig(), file=sys.stderr )
