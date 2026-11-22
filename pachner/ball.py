"""
Enumerates the triangulations within a ball in the Pachner graph, centred at
some given triangulation.
"""
from multiprocessing import Queue
from queue import Empty
import sys
from timeit import default_timer
from regina import *


def withOctahedronFlips( tri, edge ):
    """
    Yields all possible triangulations obtained from the given one by a
    single octahedron flip (i.e., 4-4 move) around the given edge.
    """
    for axis in range(2):
        newTri = tri.with44( edge, axis )
        if newTri is not None:
            yield newTri
    return


def withPillowFlips( tri, edge ):
    """
    Yields all possible triangulations obtained from the given one by a
    single pillow flip around the given edge.
    """
    if edge.degree() != 2:
        return
    fTet = edge.front().tetrahedron()
    bTet = edge.back().tetrahedron()
    if fTet == bTet:
        return
    for embi in range(2):
        emb = edge.embedding(embi)
        untouchedEmb = edge.embedding(1 - embi)
        for opp in range(2):
            otherTet = emb.tetrahedron().adjacentTetrahedron(
                    emb.vertices()[opp] )
            if otherTet == fTet or otherTet == bTet:
                continue
            newTri = Triangulation3(tri)
            newTet = newTri.tetrahedron( untouchedEmb.tetrahedron().index() )
            assert newTri.pachner( newTri.triangle(
                emb.tetrahedron().triangle( emb.vertices()[opp] ).index() ) )
            if newTri.pachner( newTet.edge( untouchedEmb.edge() ) ):
                yield newTri
    return


def withPrismFlip( tri, edge ):
    """
    If possible, returns the triangulation obtained from the given one by a
    single prism flip around the given edge.
    """
    if edge.degree() != 5:
        return None
    faceIndicesAroundEdge = dict()
    oddTets = dict()
    for emb in edge.embeddings():
        # Get a face incident around edge.
        fi = emb.tetrahedron().triangle( emb.vertices()[3] ).index()
        if fi in faceIndicesAroundEdge:
            faceIndicesAroundEdge[fi] += 1
        else:
            faceIndicesAroundEdge[fi] = 1

        # Check tetrahedron incidence parity.
        teti = emb.tetrahedron().index()
        if teti in oddTets:
            del oddTets[teti]
        else:
            oddTets[teti] = emb
    if len(oddTets) != 1:
        return None
    _, untouchedEmb = oddTets.popitem()
    for fi in faceIndicesAroundEdge:
        if faceIndicesAroundEdge[fi] != 2:
            continue
        newTri = Triangulation3(tri)
        newTet = newTri.tetrahedron( untouchedEmb.tetrahedron().index() )
        if newTri.pachner( newTri.triangle(fi) ):
            if newTri.pachner( newTet.edge( untouchedEmb.edge() ) ):
                return newTri
    return None


def pachnerNeighbours( sig, maxSize, useCompositeMoves=True ):
    """
    Yields all neighbours in the Pachner graph of the given isomorphism
    signature.

    For compatibility with Regina 7.4, this routine always outputs neighbours
    as 1st-generation isomorphism signatures.
    """
    tri = Triangulation3.fromSig(sig)

    # Edge moves.
    for edge in tri.edges():
        # 3-2 moves.
        newTri = tri.withPachner(edge)
        if newTri is not None:
#            print("3-2 MOVE!")
#            sys.stdout.flush()
            yield newTri.isoSig()

        # Composite edge moves.
        if useCompositeMoves:
            for newTri in withOctahedronFlips( tri, edge ):
                yield newTri.isoSig()
            for newTri in withPillowFlips( tri, edge ):
                yield newTri.isoSig()
            newTri = withPrismFlip( tri, edge )
            if newTri is not None:
                yield newTri.isoSig()

    # 2-3 moves.
    if tri.size() < maxSize:
        for face in tri.triangles():
            newTri = tri.withPachner(face)
            if newTri is not None:
                yield newTri.isoSig()
    return


def ballInPachnerGraph( sig, radius, height, useCompositeMoves=True ):
    """
    Returns the ball in the Pachner graph of the given radius centred at the
    given isomorphism signature.
    """
    sphereSize = { 0: 1 }
    if radius < 1:
        return sphereSize
    distance = { sig: 0 }
    toExplore = Queue()
    toExplore.put_nowait(sig)
    maxSize = Triangulation3.fromSig(sig).size() + height
    outerSphereRadius = 0
    while True:
        try:
            s = toExplore.get( True, 0.001 )
        except Empty:
            break
        if distance[s] > outerSphereRadius:
            # If we're already exploring a triangulation at distance[s], then
            # we must have finished enumerating everything at this distance.
            outerSphereRadius = distance[s]
            print( "Time: {:.6f}. Radius {}: {}".format(
                default_timer() - start,
                outerSphereRadius, sphereSize[outerSphereRadius] ) )
            sys.stdout.flush()
        for neighbour in pachnerNeighbours( s, maxSize, useCompositeMoves ):
            if neighbour not in distance:
                r = distance[s] + 1
                if r in sphereSize:
                    sphereSize[r] += 1
                else:
                    sphereSize[r] = 1
                distance[neighbour] = r
                if r < radius:
                    toExplore.put_nowait(neighbour)
    return sphereSize


if __name__ == "__main__":
    USE_COMPOSITE_MOVES = False
    sig = sys.argv[1]
    radius = int( sys.argv[2] )
    height = int( sys.argv[3] )
    start = default_timer()
    print( ballInPachnerGraph( sig, radius, height, USE_COMPOSITE_MOVES ) )
    print( "{:.6f}".format( default_timer() - start ) )
