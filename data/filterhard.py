"""
Filter out PR-hard knots from a given collection of knots.

This script accepts a single file path as input. Each line of the given file
must be a Regina knot/link signature (either 1st or 2nd generation)
describing a knot (i.e., a one-component link).
"""
from os import cpu_count
import sys
from regina import *

# Make sure this script can find local modules.
from pathlib import Path
try:
    PARENT_DIR = str(Path(__file__).resolve().parents[1])
except NameError:
    pass
else:
    if PARENT_DIR not in sys.path:
        sys.path.insert(0, PARENT_DIR)
from simplify import simplifyLevel


if __name__ == "__main__":
    filepath = sys.argv[1]
    hardSigs = set()
    with open( filepath, 'r' ) as sigfile:
        for sigline in sigfile:
            knot = Link.fromSig( sigline.rstrip() )
            knotSize = knot.size()
            while True:
                simp = simplifyLevel( knot, cpu_count() )
                if simp is None:
                    # No further simplification possible.
                    break
                else:
                    knot = simp
                    knotSize = knot.size()
            if knotSize:
                hardSigs.add( knot.knotSig() )
    for hs in hardSigs:
        print(hs)
