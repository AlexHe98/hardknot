"""
Enumerates the triangulations within a ball in the Pachner graph, centred at
some given triangulation.
"""
from multiprocessing import SimpleQueue
import sys
from timeit import default_timer
from regina import *


def pachnerNeighbours( sig, maxSize ):
    """
    Yields all neighbours in the Pachner graph of the given isomorphism
    signature.

    For compatibility with Regina 7.4, this routine always outputs neighbours
    as 1st-generation isomorphism signatures.
    """
    tri = Triangulation3.fromSig(sig)

    # 3-2 moves.
    for edge in tri.edges():
        newTri = tri.withPachner(edge)
        if newTri is not None:
            yield newTri.isoSig()

    # 2-3 moves.
    if tri.size() < maxSize:
        for face in tri.triangles():
            newTri = tri.withPachner(face)
            if newTri is not None:
                yield newTri.isoSig()
    return


def ballInPachnerGraph( sig, radius, height ):
    """
    Returns the ball in the Pachner graph of the given radius centred at the
    given isomorphism signature.
    """
    sphereSize = { 0: 1 }
    if radius < 1:
        return sphereSize
    distance = { sig: 0 }
    toExplore = SimpleQueue()
    toExplore.put(sig)
    maxSize = Triangulation3.fromSig(sig).size() + height
    while not toExplore.empty():
        s = toExplore.get()
        for neighbour in pachnerNeighbours( s, maxSize ):
            if neighbour not in distance:
                r = distance[s] + 1
                if r in sphereSize:
                    sphereSize[r] += 1
                else:
                    sphereSize[r] = 1
                distance[neighbour] = r
                if r < radius:
                    toExplore.put(neighbour)
    return sphereSize


if __name__ == "__main__":
    sig = sys.argv[1]
    radius = int( sys.argv[2] )
    height = int( sys.argv[3] )
    start = default_timer()
    print( ballInPachnerGraph( sig, radius, height ) )
    print( "{:.6f}".format( default_timer() - start ) )
