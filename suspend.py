"""
Construct the suspension of a given closed 3-manifold triangulation.

The 3-manifold triangulation should be given as an iso sig (either 1st- or
2nd-generation).
"""
import sys
from regina import *


def suspension(tri):
    """
    Constructs the suspension of the given closed 3-manifold triangulation.
    """
    if not tri.isClosed():
        raise ValueError( "suspension() requires a closed triangulation" )
    susp = Triangulation4()
    size = tri.size()
    north = susp.newPentachora(size)
    south = susp.newPentachora(size)
    for face in tri.triangles():
        front = face.front()
        myTet = front.tetrahedron()
        myTeti = myTet.index()
        myFace = front.face()
        gluingDim4 = Perm5.extend( myTet.adjacentGluing(myFace) )
        yourTeti = face.back().tetrahedron().index()
        north[myTeti].join( myFace, north[yourTeti], gluingDim4 )
        south[myTeti].join( myFace, south[yourTeti], gluingDim4 )
    for i in range(size):
        north[i].join( 4, south[i], Perm5() )
    return susp


if __name__ == "__main__":
    sig3 = sys.argv[1]
    tri3 = Triangulation3.fromSig(sig3)
    print()

    # Print details of the given triangulation.
    try:
        print( tri3.neoSig() )
    except AttributeError:
        # neoSig() not present in Regina 7.4.1 and earlier.
        pass
    print( tri3.isoSig() )

    # Print details of the suspension.
    susp = suspension(tri3)
    try:
        print( susp.neoSig() )
    except AttributeError:
        # neoSig() not present in Regina 7.4.1 and earlier.
        pass
    print( susp.isoSig() )
