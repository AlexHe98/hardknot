"""
Attempt to build hard 3-spheres from the PR-hard knots of Applebaum et al.

17 Nov 2026: This produced the following 3-sphere triangulation:
    -cpbLLvLLwvwQALvQPwzMwLLvwwLMLAQLAQMwMvAPPzLzzPAQQQAvQLQkbadaiaiahanakalasanamapasawatauaxavazaBaAayaGaHaJaEaIaJaHaUaRaPaOaMaTaPaOaQaOaUaXaUaXaZa1aWa5a0aZa9a2a9a+a4aabfb+adbbbdbbb+aebibcbibcbebibebhblbkblbnbmbobobnbobdwrrrttdwgnjkumaplvwrrtuogvfjqallwdtlltkgvrnlvhjnxtgkbttreddaforogwssgnxukhkipmn
"""
import sys
from timeit import default_timer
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
from glueknots import glueKnotExteriors


if __name__ == "__main__":
    FILEPATH = "data/gdm-unknotting/certified-hard.sig"
    FIG8 = Link.fromSig("eabcdbadcvbZa")
    VERBOSE = False
    SIMPLIFY = True
    USE_LOOPS = False
    # For the Applebaum dataset, it's much faster _not_ to use GAP.
    USE_GAP = False
    with open( FILEPATH, 'r' ) as sigfile:
        for sigline in sigfile:
            knot = Link.fromSig( sigline.rstrip() )
            tri = glueKnotExteriors( knot, FIG8,
                                    VERBOSE, SIMPLIFY, USE_LOOPS, USE_GAP )

            # See if the triangulation is really hard.
            MAX_CONSEC_FAILURES = 3
            start = default_timer()
            try:
                simplifiedNow = tri.simplifyUpDown()
            except AttributeError:
                sys.exit()
            if simplifiedNow:
                failures = 0
            else:
                failures = 1
            while failures < MAX_CONSEC_FAILURES:
                simplifiedNow = tri.simplifyUpDown()
                if simplifiedNow:
                    failures = 0
                else:
                    failures += 1
            print( tri.size(), tri.isoSig(),
                  "{:.6f}".format( default_timer() - start ) )
