"""
Glue two knot exteriors together by exchanging meridian and longitude curves.
"""
import sys
from regina import *
from exterior import exteriorMeridianLongitude


def glueKnotExteriors( myKnot, yourKnot, verbose=False, simplify=True,
                      useBoundaryLoops=False, useGAP=True ):
    """
    Returns a triangulation of the closed 3-manifold obtained by gluing two
    knot exteriors by exchanging meridian and longitude curves.

    Each knot exterior can be provided in either of the following ways:
    --> As a Regina Link.
    --> As a Regina Triangulation3 representing the exterior. In this case,
        it is the user's responsibility to ensure that the triangulation is
        indeed a knot exterior, and the useBoundaryLoops argument will be
        ignored.

    Regardless of how either knot exterior K is provided in the input, this
    routine will run exteriorMeridianLongitude(K, useBoundaryLoops, useGAP).
    This routine will pass on any exceptions (see below) which are raised by
    exteriorMeridianLongitude().

    Exceptions
    --> FileNotFoundError
            The GAP-assisted computation failed because the required
            retria/meridian is missing.
    """
    myTri, myMer, myLong = exteriorMeridianLongitude(
            myKnot, verbose, useBoundaryLoops, useGAP )
    if ( type(yourKnot) is type(myKnot) ) and ( yourKnot == myKnot ):
        yourTri, yourMer, yourLong = myTri, myMer, myLong
    else:
        yourTri, yourMer, yourLong = exteriorMeridianLongitude(
                yourKnot, verbose, useBoundaryLoops, useGAP )
    myBC = myTri.boundaryComponent(0)
    yourBC = yourTri.boundaryComponent(0)

    # Figure out how to do the gluing. In particular, we keep track of vertex
    # roles as follows:
    #   (0) Vertex opposite the boundary face.
    #   (1) Boundary vertex opposite the meridian.
    #   (2) Boundary vertex opposite the longitude.
    #   (3) Boundary vertex common to both the meridian and longitude.
    myTeti = []
    myVertRoles = []
    yourTeti = []
    yourVertRoles = []
    for f in range(2):
        # Roles for myTri.
        myFront = myBC.triangle(f).front()
        myTet = myFront.tetrahedron()
        myTeti.append( myTet.index() )
        myOppVert = myFront.face()
        myRoles = [ myOppVert, None, None, None ]
        for v in range(4):
            if v == myOppVert:
                continue
            ends = {0,1,2,3} - {v,myOppVert}
            ei = myTet.edge(*ends).index()
            if ei == myMer.index():
                myRoles[1] = v
            elif ei == myLong.index():
                myRoles[2] = v
            else:
                myRoles[3] = v
        myVertRoles.append( Perm4(*myRoles) )

        # Roles for yourTri.
        yourFront = yourBC.triangle(f).front()
        yourTet = yourFront.tetrahedron()
        yourTeti.append( yourTet.index() + myTri.size() )
        yourOppVert = yourFront.face()
        yourRoles = [ yourOppVert, None, None, None ]
        for v in range(4):
            if v == yourOppVert:
                continue
            ends = {0,1,2,3} - {v,yourOppVert}
            ei = yourTet.edge(*ends).index()
            if ei == yourMer.index():
                yourRoles[1] = v
            elif ei == yourLong.index():
                yourRoles[2] = v
            else:
                yourRoles[3] = v
        yourVertRoles.append( Perm4(*yourRoles) )

    # Perform the gluing.
    myTri.insertTriangulation(yourTri)
    for f in range(2):
        myTri.tetrahedron( myTeti[f] ).join(
                myVertRoles[f][0],
                myTri.tetrahedron( yourTeti[f] ),
                yourVertRoles[f] * Perm4(1,2) * myVertRoles[f].inverse() )
    assert myTri.isClosed()
    if simplify:
        simplifiedNow = True
        while simplifiedNow:
            simplifiedNow = myTri.simplify()
            if not simplifiedNow:
                simplifiedNow = myTri.simplify()
    return myTri


if __name__ == "__main__":
    RandomEngine.reseedWithHardware()
    myKnotSig = sys.argv[1]
    try:
        yourKnotSig = sys.argv[2]
    except IndexError:
        yourKnotSig = "eabcdbadcvbZa"   # Figure-eight knot.
    try:
        useBoundaryLoops = bool( int( sys.argv[3] ) )
    except IndexError:
        useBoundaryLoops = False
    try:
        useGAP = bool( int( sys.argv[4] ) )
    except IndexError:
        useGAP = True

    # Try to parse as either Link or Triangulation3.
    try:
        myKnot = Link(myKnotSig)
    except InvalidArgument:
        myKnot = Triangulation3(myKnotSig)
    try:
        yourKnot = Link(yourKnotSig)
    except InvalidArgument:
        yourKnot = Triangulation3(yourKnotSig)

    # Do the construction.
    verbose = True
    simplify = True
    attemptedHardTriSig = glueKnotExteriors(
            myKnot, yourKnot, verbose, simplify,
            useBoundaryLoops, useGAP ).isoSig()
    print(attemptedHardTriSig)
    tri = Triangulation3(attemptedHardTriSig)
    print( f"Size: {tri.size()}" )
    sys.stdout.flush()

    # See if the triangulation really is hard.
    MAX_CONSEC_FAILURES = 3
    try:
        simplifiedNow = tri.simplifyUpDown(512)
    except AttributeError:
        sys.exit()
    else:
        if simplifiedNow:
            failures = 0
        else:
            failures = 1
        print( f"Size: {tri.size()}" )
        sys.stdout.flush()
        while failures < MAX_CONSEC_FAILURES:
            simplifiedNow = tri.simplifyUpDown(512)
            if simplifiedNow:
                failures = 0
            else:
                failures += 1
            print( f"Size: {tri.size()}" )
            sys.stdout.flush()
    print( tri.isoSig() )
