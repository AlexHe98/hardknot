"""
Basic tests for hard unknot diagrams.
"""
import sys
from impl.unknot import knobAndBitePD
from simplify import simplifyMonotonic


if __name__ == "__main__":
    testBraidWords = [
            [ -1, -1, -1 ],     # Trefoil (3 -ve crossings)
            [ 2, 1, 2, 1 ],     # Trefoil (3 strands)
            [ 1, -2, 1, -2 ] ]  # Figure-eight (4 crossings)
    for firstWord in testBraidWords:
        for secondWord in testBraidWords:
            pd = knobAndBitePD( firstWord, secondWord )
            knot = Link.fromPD(pd)
            print( firstWord, secondWord, knot.size() )
            simplified = True
            while simplified and knot.size() > 0:
                simplified = knot.simplify()
                print( "    {}".format( knot.size() ) )
                if not simplified:
                    simplifyHarder = simplifyMonotonic(knot)
                    if simplifyHarder is not None:
                        simplified = True
                        knot = simplifyHarder
                        print( "    {}".format( knot.size() ) )
            if knot.size() == 0:
                print( "    Zero-crossing unknot!" )
                print()
                continue

            # If the knot isn't too big, then resort to unknot recognition.
            # Otherwise, abort.
            print( "    {}".format( knot.knotSig() ) )
            sys.stdout.flush()
            complement = knot.complement()
            complement.simplify()
            complement.simplify()
            print( "    {}".format( complement.isoSig() ) )
            if complement.size() < 10:
                if not complement.isSolidTorus():
                    raise AssertionError( "Failed to construct unknot!" )
                print( "    Unknot!" )
            else:
                print( "    Too big to recognise!" )
            print()
