"""
Attempt using treewidth as a heuristic for escaping wells in the Pachner
graph.
"""
from regina import *


if __name__ == "__main__":
    #TODO TEST
    sig = "-cdc3admGbhEqHkAqIhWqIpozeuYyKu2Gds64KqkjKxKjgwArfyoXMBMPfyybgAw5LyQrgASPMBSjND4zNE6zOGm6OLiQOMAkjKsQjMGkQNUkQSMklQQkRVa7RXiJSUmlmX+kmXetn4EBT2GJo8MtV58tV6YRU-+Rpa9Bp86Jp-cuWa-tWaf8-3U+vGw0a8hpCOAvYPDPOgin-h7-wx8lUQbebnvLGka2z1bdSqysAodgcVOkPUXUzm0WHkzUt29I8qRMu1zIzgrxufSoaXe3JiJsuGbWbPHKDM7kDhyTATBrKwIWv3QKQGya"
    tri = Triangulation3(sig)
    ntd = tri.niceTreeDecomposition()
    width = ntd.width()
    print( tri.size(), width )
    print()
    improved = True
    bestWidth = width
    while improved:
        bestWidth = None
        improved = False
        for face in tri.triangles():
            up = tri.withPachner(face)
            if up is None:
                continue
            upWidth = up.niceTreeDecomposition().width()
            if upWidth < width:
                improved = True
                width = upWidth
                tri = up
                print( tri.size(), width )
                break
            elif bestWidth is None or upWidth < bestWidth:
                bestWidth = upWidth
    print()
    print(bestWidth)
