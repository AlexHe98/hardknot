"""
Attempt using treewidth as a heuristic for escaping wells in the Pachner
graph.
"""
import sys
from regina import *


def heuristicWidth(tri):
    return tri.niceTreeDecomposition().width()


def upMoves(tri):
    for face in tri.triangles():
        up = tri.withPachner(face)
        if up is None:
            continue
        yield up, heuristicWidth(up)
    return


def downMoves(tri):
    for edge in tri.edges():
        down = tri.with20(edge)
        if down is not None:
            yield down, heuristicWidth(down)
            continue
        for end in range(2):
            down = tri.with21( edge, end )
            if down is not None:
                yield down, heuristicWidth(down)
                break


def performMoveGuidedByWidth( tri, width ):
    """
    Performs a single local move on tri, with the choice being heuristically
    guided by the treewidth, and returns the new triangulation and width.
    """
    foundGoodMove = False
    for down, downWidth in downMoves(tri):
        if downWidth <= width:
            foundGoodMove = True
            newTri = Isomorphism3.random( down.size() )(down)
            newWidth = downWidth
            break
    if not foundGoodMove:
        bestWidth = None
        for up, upWidth in upMoves(tri):
            if upWidth <= width:
                foundGoodMove = True
                newTri = Isomorphism3.random( up.size() )(up)
                newWidth = upWidth
                break
            elif bestWidth is None or upWidth < bestWidth:
                bestWidth = upWidth
                choices = [up]
            elif upWidth == bestWidth:
                choices.append(up)
    if foundGoodMove:
        print( newTri.size(), newWidth )
        sys.stdout.flush()
        return newTri, newWidth

    # Pick one from choices.
    randomIndex = RandomEngine.rand( len(choices) )
    newTri = choices[randomIndex]
    newWidth = newTri.niceTreeDecomposition().width()
    print( newTri.size(), newWidth, f"<-- one of {len(choices)} choices" )
    sys.stdout.flush()
    return newTri, newWidth


def blowUpUsingWidth( tri, height ):
    """
    Blows up the given triangulation to the given excess height, using
    treewidth to heuristically guide all the chosen moves.
    """
    ntd = tri.niceTreeDecomposition()
    width = ntd.width()
    startSize = tri.size()
    print( startSize, width )
    print()
    sys.stdout.flush()
    while tri.size() < startSize + height:
        tri, width = performMoveGuidedByWidth( tri, width )
    print()
    print( tri.size(), width )
    return


def blowUpThenShuffleUsingWidth( tri, height, shuffles ):
    """
    Randomly blows up the given triangulation to the given excess height, and
    then uses treewidth to guide the given number of extra shuffling moves.
    """
    ntd = tri.niceTreeDecomposition()
    width = ntd.width()
    startSize = tri.size()
    print( startSize, width )
    print()
    sys.stdout.flush()
    while tri.size() < startSize + height:
        for up, upWidth in upMoves(tri):
            tri, width = up, upWidth
            print( tri.size(), width )
            sys.stdout.flush()
            break
    for _ in range(shuffles):
        tri, width = performMoveGuidedByWidth( tri, width )
    print()
    print( tri.size(), width )
    return


if __name__ == "__main__":
    RandomEngine.reseedWithHardware()
    #TODO TEST
    sig = "-cdc3admGbhEqHkAqIhWqIpozeuYyKu2Gds64KqkjKxKjgwArfyoXMBMPfyybgAw5LyQrgASPMBSjND4zNE6zOGm6OLiQOMAkjKsQjMGkQNUkQSMklQQkRVa7RXiJSUmlmX+kmXetn4EBT2GJo8MtV58tV6YRU-+Rpa9Bp86Jp-cuWa-tWaf8-3U+vGw0a8hpCOAvYPDPOgin-h7-wx8lUQbebnvLGka2z1bdSqysAodgcVOkPUXUzm0WHkzUt29I8qRMu1zIzgrxufSoaXe3JiJsuGbWbPHKDM7kDhyTATBrKwIWv3QKQGya"
    height = int( sys.argv[1] )
    shuffles = int( sys.argv[2] )
    tri = Triangulation3(sig)
    blowUpThenShuffleUsingWidth( tri, height, shuffles )
    tri.simplify()
    print( tri.size() )
    tri.simplify()
    print( tri.size() )
