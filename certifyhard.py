"""
Certify PR-hardness for a collection of knots.

This script accepts a single file path as input. Each line of the given file
must be a Regina knot/link signature (either 1st or 2nd generation)
describing a knot (i.e., a one-component link).
"""
from os import cpu_count
import sys
from timeit import default_timer
from regina import *
from simplify import simplifyLevel


if __name__ == "__main__":
    filepath = sys.argv[1]
    hardSigs = dict()
    with open( filepath, 'r' ) as sigfile:
        for sigline in sigfile:
            knot = Link.fromSig( sigline.rstrip() )
            initSize = knot.size()
            simpSize = initSize
            start = default_timer()
            while True:
                simp = simplifyLevel( knot, cpu_count() )
                if simp is None:
                    # No further simplification possible.
                    break
                else:
                    knot = simp
                    simpSize = simp.size()
            print( initSize, simpSize,
                  "{:.6f}".format( default_timer() - start ) )
            if simpSize:
                hs = knot.knotSig()
                if hs in hardSigs:
                    hardSigs[hs] += 1
                else:
                    hardSigs[hs] = 1
    print()
    print( len(hardSigs) )
    for hs in hardSigs:
        count = hardSigs[hs]
        if count > 1:
            marker = "!!!"
        else:
            marker = "   "
        print( marker, hs, hardSigs[hs] )
