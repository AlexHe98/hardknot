"""
Convert a knot diagram into a grid diagram.
"""
import sys
from typing import NamedTuple
from regina import *
import snappy
from spherogram.links.orthogonal import OrthogonalLinkDiagram
from impl.pd import PDBuilder


def gridDiagramCoordinates(link):
    """
    Converts the given SnapPy Link into a list of coordinates for corners of
    a grid diagram, sorted in order of traversal.

    At present, this routine requires the given link to be a knot (i.e., a
    one-component link).
    """
    # At least for now, we require the link to be a knot.
    if len(link.link_components) != 1:
        raise ValueError( "At present, gridDiagramCoordinates() requires " +
                         "the input to be a knot" )
    vertices, arrows, crossings = OrthogonalLinkDiagram(link).plink_data()

    # Implementation of plink_data() seems to place all vertices at
    # coordinates that are integer multiples of 10.
    reducedVertices = []
    for x, y in vertices:
        assert x % 10 == 0
        assert y % 10 == 0
        reducedVertices.append( ( x//10 - 1, y//10 - 1 ) )
    verticesByX, verticesByY = _vertexIndicesByXY(reducedVertices)

    # Shift so that every horizontal arrow gets its own row and every
    # vertical arrow gets its own column.
    xShift = 0
    for x in sorted( verticesByX.keys() ):
        currentVertices = verticesByX[x]

        # We need to ensure that the currentVertices are ordered so that for
        # each k >= 0, items (2*k) and (2*k + 1) correspond to vertices that
        # are adjacent along the link. We mostly get this for free from
        # _vertexIndicesByXY(), with the only possible exception being the
        # case where we straddle the start and end of our traversal of the
        # link component.
        #TODO Investigate how to extend this fix for multi-component links.
        if currentVertices[0] == 0 and currentVertices[1] != 1:
            currentVertices = currentVertices[1:] + [0]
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

        # We need to ensure that the currentVertices are ordered so that for
        # each k >= 0, items (2*k) and (2*k + 1) correspond to vertices that
        # are adjacent along the link. We mostly get this for free from
        # _vertexIndicesByXY(), with the only possible exception being the
        # case where we straddle the start and end of our traversal of the
        # link component.
        #TODO Investigate how to extend this fix for multi-component links.
        if currentVertices[0] == 0 and currentVertices[1] != 1:
            currentVertices = currentVertices[1:] + [0]
        assert len(currentVertices) >= 2
        assert len(currentVertices) % 2 == 0
        for k in range( len(currentVertices) // 2 ):
            if k > 0:
                yShift += 1
            for i in range( 2*k, 2*k + 2 ):
                oldX, oldY = reducedVertices[ currentVertices[i] ]
                reducedVertices[ currentVertices[i] ] = (
                        oldX, oldY + yShift )
    verticesByX, verticesByY = _vertexIndicesByXY(reducedVertices)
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
        verticesByX, verticesByY = _vertexIndicesByXY(reducedVertices)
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

    # Sort in order of traversal.
    return list( _traverseCorners(reducedVertices) )


def gridStrandEnds(coords):
    """
    Returns a pair of dictionaries describing the sorted ends of the vertical
    strands and of the horizontal strands.
    """
    verticalStrandEnds = dict()
    horizontalStrandEnds = dict()
    for x, y in coords:
        if x in verticalStrandEnds:
            ends = verticalStrandEnds[x]
            assert len(ends) == 1
            if y < ends[0]:
                ends.insert( 0, y )
            else:
                assert y > ends[0]
                ends.append(y)
        else:
            verticalStrandEnds[x] = [y]
        if y in horizontalStrandEnds:
            ends = horizontalStrandEnds[y]
            assert len(ends) == 1
            if x < ends[0]:
                ends.insert( 0, x )
            else:
                assert x > ends[0]
                ends.append(x)
        else:
            horizontalStrandEnds[y] = [x]
    return verticalStrandEnds, horizontalStrandEnds


def _traverseCorners(coords):
    """
    Yields, in order of traversal, all the corners of the grid diagram
    described by the given coordinates.
    """
    for x, y, _ in _traverseCoords(coords):
        yield (x, y)
    return


def _traverseCoords(coords):
    verticalStrandEnds, horizontalStrandEnds = gridStrandEnds(coords)
    startX, startY = 0, verticalStrandEnds[0][0]
    currentX, currentY = startX, startY
    while True:
        # Traverse vertical strand.
        crossingsAlongStrand = []
        for nextY in verticalStrandEnds[currentX]:
            if nextY != currentY:
                break
        step = 1 if nextY > currentY else -1
        for y in range( currentY + step, nextY, step ):
            left, right = horizontalStrandEnds[y]
            if left < currentX and right > currentX:
                crossingsAlongStrand.append( ( currentX, y ) )
        yield currentX, currentY, crossingsAlongStrand
        currentY = nextY

        # Traverse horizontal strand.
        crossingsAlongStrand = []
        for nextX in horizontalStrandEnds[currentY]:
            if nextX != currentX:
                break
        step = 1 if nextX > currentX else -1
        for x in range( currentX + step, nextX, step ):
            bottom, top = verticalStrandEnds[x]
            if bottom < currentY and top > currentY:
                crossingsAlongStrand.append( ( x, currentY ) )
        yield currentX, currentY, crossingsAlongStrand
        currentX = nextX

        # Have we finished the traversal?
        if currentX == startX:
            assert currentY == startY
            break
    return


def gridToPD(coords):
    """
    Converts the given grid diagram coordinates into a PD code.
    """
    verticalStrandEnds, horizontalStrandEnds = gridStrandEnds(coords)

    # Traverse the diagram and build the PD code.
    builder = PDBuilder()   # Initially no crossings.
    crossingIndex = dict()
    traversal = _traverseCoords(coords)
    for verticalStrand, horizontalStrand in zip( traversal, traversal ):
        vx, vy, vCrossings = verticalStrand
        hx, hy, hCrossings = horizontalStrand
        assert vx == hx
        assert vy != hy

        # Traverse all overcrossings along the vertical strand.
        #
        # We assume for now that the understrand always comes in from the
        # left. Running builder.finalClean() at the very end of the
        # construction will fix this if necessary.
        for crossing in vCrossings:
            if crossing not in crossingIndex:
                crossingIndex[crossing] = len(crossingIndex)
                builder.newCrossing()
            if vy < crossing[1]:
                builder.overForwards( crossingIndex[crossing] )
            else:
                builder.overBackwards( crossingIndex[crossing] )

        # Traverse all undercrossings along the horizontal strand.
        for crossing in hCrossings:
            if crossing not in crossingIndex:
                crossingIndex[crossing] = len(crossingIndex)
                builder.newCrossing()
            if hx < crossing[0]:
                builder.underForwards( crossingIndex[crossing] )
            else:
                builder.underBackwards( crossingIndex[crossing] )

    # Fix the last strand and the over-crossings before we return.
    builder.finalClean()
    return builder.pd()


def formatGridDiagram(coords):
    """
    Converts the given grid diagram coordinates into a string in a standard
    format.

    In detail, the string will be a semicolon-separated list of strings of
    the form "(x,y)" (with no spaces), where each (x, y) is one of the
    coordinates specifying a corner of the grid diagram.
    """
    ans = ""
    for x, y in coords:
        ans += f"({x},{y});"
    return ans[:-1]


def _vertexIndicesByXY(vertices):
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
    # Try to parse user input as a knot.
    data = sys.argv[1]
    try:
        snappyLink = snappy.Link(data)
    except ValueError:
        reginaLink = Link(data)
        pd = reginaLink.pdData()
        snappyLink = snappy.Link(pd)
    else:
        pd = snappyLink.PD_code( min_strand_index=1 )
        reginaLink = Link.fromPD(pd)
    if reginaLink.countComponents() != 1:
        print( "At present, we only work with knots!" )
        sys.exit()

    # Provide option to specify a file to save the output.
    try:
        filename = sys.argv[2]
    except IndexError:
        filename = None

    # Convert to grid diagram and do a quick sanity check.
    coords = gridDiagramCoordinates(snappyLink)

    # Sanity check.
    recon = gridToPD(coords)
    allowReflection = False
    allowReversal = True
    allowRotation = True
    expectedSig = reginaLink.knotSig(
            allowReflection, allowReversal, allowRotation )
    actualSig = Link.fromPD(recon).knotSig(
            allowReflection, allowReversal, allowRotation )
    assert expectedSig == actualSig

    # Output
    output = formatGridDiagram(coords)
    print(output)
    if filename is None:
        sys.exit()
    with open( filename, 'x' ) as file:
        file.write( f"{output}\n" )
