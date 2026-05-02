"""
Construct interesting triangulations of the 3-sphere by plugging knot
exteriors into a complicated central block.
"""
from timeit import default_timer
import sys
from regina import *


# Tight encoding for the central block into which we can plug two nontrivial
# knot exteriors to obtain a 3-sphere.
#
# On one side, which we refer to as side 0, we have:
#   --- meridian running along edges 0(03) and 3(31)
#   --- longitude running along edges 0(01) and 3(01)
#
# On the other side, which we refer to as side 1, we have:
#   --- meridian running along edges 25(23) and 42(03)
#   --- longitude running along edges 25(21) and 42(13)
#
# For each nontrivial exterior, we plug it into one of the sides via
# face-gluings that swap meridians and longitudes.
_CENTRAL_BLOCK = '~"#!$!!%!&!%2\'!(!%8\'\'!)!*!+!*+,!)!-!++.!/!-$0!1!2!3!4!1!5!6!5$/47!5*8!6$9!:!4*:56.;!:!<!=!>!=!689%?!@!A!@7:6A!B!C!!A%@%D!E!F!>4G!E/H!I!J!K!L!L7M!K5N!K1O!P!O+Q!R!S!T!U!S/V!W!X!H"X7Y!X.Y,Z!M0[!O2[\'M4!\\!]!^!_!`!_3a!U&_%b!c!U6T6d!_%e!f!g!W.h!i!j!\\#h+\\#a/Z+[*k!f.l!m!c8n!o!p!l!h6a$k)b"k1o!q!i0r!s!i0t!i8p%u!v!w!v7j"l-k)s1q(o(p"q(u,x!y!w*z!y7~!!y7t&~!7v$~!)v6z/w8z/z,~!6y2'

# Tetrahedron indices incident to the boundary of the central block.
_CENTRAL_BDRY_TET = [ [0,3], [25,42] ]

# Permutations which record the meridian and longitude edge labellings for
# the central block, as described above.
#
# For each i,j in {0,1}, let t denote the tetrahedron at index
# _CENTRAL_BDRY_TET[i][j] of the central block, and let p denote the
# permutation _CENTRAL_BDRY_ROLES[i][j]. We have the following:
#   --- p[0] gives the corner of t that is incident to both the meridian and
#       longitude of side i
#   --- p[1] gives the corner of t that is incident to only the meridian of
#       side i
#   --- p[2] gives the corner of t that is incident to only the longitude of
#       side i
#   --- p[3] gives the corner of t that is opposite the boundary face of t
_CENTRAL_BDRY_ROLES = [
        [ Perm4(0,3,1,2), Perm4(1,3,0,2) ],
        [ Perm4(2,3,1,0), Perm4(3,0,1,2) ] ]


def repeatedlySimplify(tri):
    """
    Repeatedly runs tri.simplify() until this fails to simplify tri any
    further.
    """
    simplified = tri.simplify()
    while simplified:
        simplified = tri.simplify()
    return


def pluggedS3( knot0, knot1 ):
    """
    Returns a triangulation of the 3-sphere given by plugging in exteriors of
    the two given knots into a complicated central block.
    """
    tri = Triangulation3.tightDecoding(_CENTRAL_BLOCK)
    knots = [ knot0, knot1 ]
    for i in range(2):
        knot = knots[i]
        ext = knot.complement()
        repeatedlySimplify(ext)
        ext.idealToFinite()
        ext.minimiseBoundary()
        repeatedlySimplify(ext)

        # Find the meridian and longitude in ext, and figure out the vertex
        # roles for the boundary-incident tetrahedra so that we can perform
        # the gluing that swaps meridians and longitudes.
        mer, lon = ext.meridianLongitude()
        lmVertices = dict()
        for embi, f in [ ( 0, 3 ), ( lon.degree() - 1, 2 ) ]:
            emb = lon.embedding(embi)
            tetIndex = emb.tetrahedron().index()
            ver = emb.vertices()
            lmVertices[ ( tetIndex, ver[f] ) ] = [ { ver[0], ver[1] } ]
        for embi, f in [ ( 0, 3 ), ( mer.degree() - 1, 2 ) ]:
            emb = mer.embedding(embi)
            tetIndex = emb.tetrahedron().index()
            ver = emb.vertices()
            lmVertices[ ( tetIndex, ver[f] ) ].append( { ver[0], ver[1] } )
        prevSize = tri.size()
        bdryTet = []
        bdryRoles = []
        for key, val in lmVertices.items():
            tetIndex, f = key
            bdryTet.append( prevSize + tetIndex )
            lmIntersection = val[0].intersection( val[1] )
            lonVertex = val[0].difference(lmIntersection).pop()
            merVertex = val[1].difference(lmIntersection).pop()
            commonVertex = lmIntersection.pop()
            bdryRoles.append(
                    Perm4( commonVertex, lonVertex, merVertex, f ) )

        # Plug ext into side i.
        tri.insertTriangulation(ext)
        for j in range(2):
            tri.tetrahedron( _CENTRAL_BDRY_TET[i][j] ).join(
                    _CENTRAL_BDRY_ROLES[i][j][3],
                    tri.tetrahedron( bdryTet[j] ),
                    bdryRoles[j] * _CENTRAL_BDRY_ROLES[i][j].inverse() )

    repeatedlySimplify(tri)
    return tri


if __name__ == "__main__":
    start = default_timer()
    tri = pluggedS3(
            Link.fromSig( sys.argv[1] ),
            Link.fromSig( sys.argv[2] ) )
    print( "Time: {:.6f}".format( default_timer() - start ) )
    print( "Size: {}".format( tri.size() ) )
    print( "Homology sanity check: {}".format( tri.homology(1) ) )
    print( "Iso sig: {}".format( tri.isoSig() ) )
