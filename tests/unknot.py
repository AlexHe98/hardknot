"""
Basic tests for hard unknot diagrams.
"""
from impl.unknot import knobAndBitePD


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
            if knot.size() == 0:
                print( "    Zero-crossing unknot!" )
                print()
                continue

            # Resort to solid torus recognition.
            print( "    {}".format( knot.sig() ) )
            if not knot.complement().isSolidTorus():
                raise AssertionError( "Failed to construct unknot!" )
            print( "    Unknot!" )
            print()
