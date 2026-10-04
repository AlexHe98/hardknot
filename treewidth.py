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


if __name__ == "__main__":
    RandomEngine.reseedWithHardware()
    #TODO TEST
    sig = "-cdc3admGbhEqHkAqIhWqIpozeuYyKu2Gds64KqkjKxKjgwArfyoXMBMPfyybgAw5LyQrgASPMBSjND4zNE6zOGm6OLiQOMAkjKsQjMGkQNUkQSMklQQkRVa7RXiJSUmlmX+kmXetn4EBT2GJo8MtV58tV6YRU-+Rpa9Bp86Jp-cuWa-tWaf8-3U+vGw0a8hpCOAvYPDPOgin-h7-wx8lUQbebnvLGka2z1bdSqysAodgcVOkPUXUzm0WHkzUt29I8qRMu1zIzgrxufSoaXe3JiJsuGbWbPHKDM7kDhyTATBrKwIWv3QKQGya"
    height = int( sys.argv[1] )
    tri = Triangulation3(sig)
    ntd = tri.niceTreeDecomposition()
    width = ntd.width()
    startSize = tri.size()
    print( startSize, width )
    print()
    sys.stdout.flush()
    bestWidth = width
    while tri.size() < startSize + height:
        foundGoodMove = False
        for down, downWidth in downMoves(tri):
            if downWidth <= width:
                foundGoodMove = True
                tri = Isomorphism3.random( down.size() )(down)
                width = downWidth
                down.simplify()
                down.simplify()
                if down.size() < startSize:
                    print()
                    print( down.size() )
                    print( down.neoSig() )
                    sys.exit()
                break
        if not foundGoodMove:
            bestWidth = None
            for up, upWidth in upMoves(tri):
                if upWidth <= width:
                    foundGoodMove = True
                    tri = Isomorphism3.random( up.size() )(up)
                    width = upWidth
                    break
                elif bestWidth is None or upWidth < bestWidth:
                    bestWidth = upWidth
                    choices = [up]
                elif upWidth == bestWidth:
                    choices.append(up)
        if foundGoodMove:
            print( tri.size(), width )
            sys.stdout.flush()
            continue

        # Pick one from choices.
        randomIndex = RandomEngine.rand( len(choices) )
        tri = choices[randomIndex]
        width = tri.niceTreeDecomposition().width()
        print( tri.size(), width, f"<-- one of {len(choices)} choices" )
        sys.stdout.flush()
    print()
    print( tri.size(), width )
    tri.simplify()
    print( tri.size() )
    tri.simplify()
    print( tri.size() )
