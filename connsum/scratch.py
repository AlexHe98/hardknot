"""
Scratch work for experimenting with connected sums of census triangulations
with Regina-tough 3-spheres.
"""
import sys
from timeit import default_timer
from regina import *


# 1st-generation isomorphism signature for a 131-tetrahedron 3-sphere which
# is Regina-tough.
S3_SIG = "-cdcLLvvLLLvMwvLQLMzzzwvLwMzLAvwwLzwvzwPvPLwzvAwMAvwQzPMQPMMwLPQQzPvMPQQLLAQMPQQwLQLPMQQQQQccaeaiahapakapasaqazaAarataraEatavaHaxaCaEaSaDaEaXaXaYa1a0aOa7a8aabbbWaVaWalbibWa4a4a2a5axbubvbwb8aEb+aAbdbnbdbobfbhbEbFbkbHbJbLbKbJbMbpbmbIbobGbIbNbobQbrbUbxbVbzbvbwbYbybUbWbXbWbDbDb2b3bIbRbGb0b2b5b3b4b6bObRb1bOb0b9b5b9b7bXbacVbbcccZbbccc1b2b6b5b6b+b-b+b9b-b-bbccciivkpspdkeafgkarchgbkanbhxaiivdeqaosohafvcvjlphxsdbarbrbfgltkumtamhbgefmtasxgxnxksvtohmmaojhafffdilqdasgxsxxqalntnixniusjkrngjwwffjr"


if __name__ == "__main__":
    toughS3 = Triangulation3.fromSig(S3_SIG)
    censusPath = sys.argv[1]
    NUM_MANIFOLDS = 32
    rootPacket = regina.open(censusPath)
    if rootPacket is None:
        print( "Could not load data from the given path" )
        sys.exit()
    count = 0
    for descendant in rootPacket.descendants():
        if not isinstance( descendant, PacketOfTriangulation3 ):
            continue

        # Make sure to only take the first representative of each census
        # manifold.
        mfdName, repNum = descendant.label().split( " ", 1 )
        if repNum != ": #1" or mfdName == "S3":
            continue
        count += 1
        if count > NUM_MANIFOLDS:
            break
        connSum = Triangulation3(descendant)
        connSum.connectedSumWith(toughS3)
        connSum.simplify()
        #TODO TEST
        simp = Triangulation3(connSum)
        noSimpCount = 0
        start = default_timer()
        while noSimpCount < 3:
            if simp.simplifyUpDown():
                noSimpCount = 0
            else:
                noSimpCount += 1
        time = default_timer() - start
        print( mfdName, connSum.size(), simp.size(), "{:.6f}".format(time) )
