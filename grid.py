"""
Convert a SnapPy Link into a grid diagram.
"""
import sys
from typing import NamedTuple
from regina import *
import snappy
from spherogram.links.orthogonal import OrthogonalLinkDiagram


def gridDiagramCoordinates(link):
    """
    Converts the given SnapPy Link into grid diagram coordinates.
    """
    vertices, arrows, crossings = OrthogonalLinkDiagram(link).plink_data()

    # Implementation of plink_data() seems to place all vertices at
    # coordinates that are integer multiples of 10.
    reducedVertices = []
    for x, y in vertices:
        assert x % 10 == 0
        assert y % 10 == 0
        reducedVertices.append( ( x//10 - 1, y//10 - 1 ) )
    verticesByX, verticesByY = _verticesByXY(reducedVertices)

    # Shift so that every horizontal arrow gets its own row and every
    # vertical arrow gets its own column.
    xShift = 0
    for x in sorted( verticesByX.keys() ):
        currentVertices = verticesByX[x]
        assert len(currentVertices) >= 2
        assert len(currentVertices) % 2 == 0
        for k in range( len(currentVertices) // 2 ):
            if k > 0:
                xShift += 1
            for i in range( 2*k, 2*k + 2 ):
                oldX, oldY = reducedVertices[ currentVertices[i] ]
                reducedVertices[ currentVertices[i] ] = (
                        oldX + xShift, oldY )
    yShift = 0
    for y in sorted( verticesByY.keys() ):
        currentVertices = verticesByY[y]
        assert len(currentVertices) >= 2
        assert len(currentVertices) % 2 == 0
        for k in range( len(currentVertices) // 2 ):
            if k > 0:
                yShift += 1
            for i in range( 2*k, 2*k + 2 ):
                oldX, oldY = reducedVertices[ currentVertices[i] ]
                reducedVertices[ currentVertices[i] ] = (
                        oldX, oldY + yShift )
    verticesByX, verticesByY = _verticesByXY(reducedVertices)
    assert len(verticesByX) == len(verticesByY)

    # Find out which crossings need to be rotated to get a grid diagram.
    arrowIsVertical = []
    for tail, head in arrows:
        # Vertical if and only if endpoints have same x-coordinate.
        arrowIsVertical.append(
                reducedVertices[tail][0] == reducedVertices[head][0] )
    crossingsToRotate = []
    for over, under, _, _ in crossings:
        if arrowIsVertical[over]:
            # This crossing is already good.
            continue

        # Need to rotate this crossing.
        horTail, horHead = arrows[over]
        left, y = reducedVertices[horTail]
        right, yCheck = reducedVertices[horHead]
        assert y == yCheck
        if left > right:
            left, right = right, left
        verTail, verHead = arrows[under]
        x, bottom = reducedVertices[verTail]
        xCheck, top = reducedVertices[verHead]
        assert x == xCheck
        if bottom > top:
            bottom, top = top, bottom
        crossingsToRotate.append(
                _Crossing( x, y, left, bottom, right, top ) )

    # Perform the rotations.
    while crossingsToRotate:
        rotX, rotY, rotLeft, rotBottom, rotRight, rotTop =\
                crossingsToRotate.pop()
        newVertices = []

        # Adjust pre-existing vertices.
        for oldX, oldY in reducedVertices:
            # Handle vertices involved in the crossing that we are currently
            # rotating.
            if oldX == rotX:
                if oldY == rotBottom:
                    newVertices.append( ( rotX, rotBottom ) )
                    continue
                assert oldY == rotTop
                newVertices.append( ( rotX + 2, rotTop + 2 ) )
                continue
            elif oldY == rotY:
                if oldX == rotLeft:
                    newVertices.append( ( rotLeft, rotY + 2 ) )
                    continue
                assert oldX == rotRight
                newVertices.append( ( rotRight + 2, rotY ) )
                continue

            # Shift other vertices where necessary.
            if oldX < rotX:
                newX = oldX
            else:
                newX = oldX + 2
            if oldY < rotY:
                newY = oldY
            else:
                newY = oldY + 2
            newVertices.append( ( newX, newY ) )

        # Create the new vertices introduced by the rotation.
        newVertices.append( ( rotX, rotY + 1 ) )
        newVertices.append( ( rotX + 1, rotY ) )
        newVertices.append( ( rotX + 1, rotY + 2 ) )
        newVertices.append( ( rotX + 2, rotY + 1 ) )

        # Do a quick sanity check.
        reducedVertices = newVertices
        verticesByX, verticesByY = _verticesByXY(reducedVertices)
        assert len(verticesByX) == len(verticesByY)

        # Also need to adjust the crossingsToRotate.
        newCrossings = []
        for oldCrossing in crossingsToRotate:
            oldX, oldY, oldLeft, oldBottom, oldRight, oldTop = oldCrossing

            # Handle crossings that are collinear with the one that we're
            # currently rotating.
            if oldX == rotX:
                if oldY < rotY:
                    newCrossings.append( _Crossing(
                        oldX, oldY,
                        oldLeft, oldBottom, oldRight + 2, rotY + 1 ) )
                    continue
                assert oldY > rotY
                newCrossings.append( _Crossing(
                    oldX + 2, oldY + 2,
                    oldLeft, rotY + 1, oldRight + 2, oldTop + 2 ) )
                continue
            elif oldY == rotY:
                if oldX < rotX:
                    newCrossings.append( _Crossing(
                        oldX, oldY + 2,
                        oldLeft, oldBottom, rotX + 1, oldTop + 2 ) )
                    continue
                newCrossings.append( _Crossing(
                    oldX + 2, oldY,
                    rotX + 1, oldBottom, oldRight + 2, oldTop + 2 ) )
                continue

            # Handle all other crossings.
            if oldX < rotX:
                newX = oldX
                if oldY < rotY:
                    # Lower left
                    newY = oldY
                    newLeft = oldLeft
                    newBottom = oldBottom
                    if oldRight <= rotX:
                        newRight = oldRight
                    else:
                        newRight = oldRight + 2
                    if oldTop < rotY:
                        newTop = oldTop
                    else:
                        newTop = oldTop + 2
                else:
                    # Upper left
                    newY = oldY + 2
                    newLeft = oldLeft
                    if oldBottom < rotY:
                        newBottom = oldBottom
                    else:
                        newBottom = oldBottom + 2
                    if oldRight < rotX:
                        newRight = oldRight
                    else:
                        newRight = oldRight + 2
                    newTop = oldTop + 2
            else:
                newX = oldX + 2
                if oldY < rotY:
                    # Lower right
                    newY = oldY
                    if oldLeft <= rotX:
                        newLeft = oldLeft
                    else:
                        newLeft = oldLeft + 2
                    newBottom = oldBottom
                    newRight = oldRight + 2
                    if oldTop <= rotY:
                        newTop = oldTop
                    else:
                        newTop = oldTop + 2
                else:
                    # Upper right
                    newY = oldY + 2
                    if oldLeft < rotX:
                        newLeft = oldLeft
                    else:
                        newLeft = oldLeft + 2
                    if oldBottom <= rotY:
                        newBottom = oldBottom
                    else:
                        newBottom = oldBottom + 2
                    newRight = oldRight + 2
                    newTop = oldTop + 2
            newCrossings.append( _Crossing(
                newX, newY, newLeft, newBottom, newRight, newTop ) )
        crossingsToRotate = newCrossings
    return list( sorted(reducedVertices) )


def _verticesByXY(vertices):
    verticesByX = dict()
    verticesByY = dict()
    for i, vertex in enumerate(vertices):
        x, y = vertex
        if x in verticesByX:
            verticesByX[x].append(i)
        else:
            verticesByX[x] = [i]
        if y in verticesByY:
            verticesByY[y].append(i)
        else:
            verticesByY[y] = [i]
    return verticesByX, verticesByY


class _Crossing(NamedTuple):
    """
    Specifies the location of a crossing (but not which strand goes over nor
    which strand goes under).
    """
    x: int
    y: int
    left: int
    bottom: int
    right: int
    top: int
    pass


if __name__ == "__main__":
    sig = sys.argv[1]
    reginaLink = Link.fromSig(sig)
    pd = reginaLink.pdData()
    snappyLink = snappy.Link(pd)
    coords = gridDiagramCoordinates(snappyLink)
    print(coords)
