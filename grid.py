"""
Convert a SnapPy Link into a grid diagram.
"""
import sys
import snappy
from spherogram.links.orthogonal import OrthogonalLinkDiagram
#TODO TEST
from matplotlib import pyplot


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


if __name__ == "__main__":
    data = sys.argv[1]
    link = snappy.Link(data)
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
    rotate = []
    for over, under, _, _ in crossings:
        if arrowIsVertical[under]:
            rotate.append( (over, under) )

    # Perform the rotations.
    for over, under in rotate:
        left, right = arrows[over]
        if reducedVertices[left][0] > reducedVertices[right][0]:
            left, right = right, left
        top, bottom = arrows[under]
        if reducedVertices[bottom][1] > reducedVertices[top][1]:
            top, bottom = bottom, top

        #
        #TODO
        pass
    #TODO TEST
    print( f"Vertices:  {reducedVertices}" )
    print( f"Arrows:    {arrows}" )
    print( f"Crossings: {crossings}" )
    print( dict( sorted( verticesByX.items() ) ) )
    print( dict( sorted( verticesByY.items() ) ) )
    print( arrowIsVertical )
    print( rotate )
    x, y = zip(*reducedVertices)
    pyplot.scatter( x, y )
    pyplot.show()
    #link.view().window.mainloop()
