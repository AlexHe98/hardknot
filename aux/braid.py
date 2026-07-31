"""
Helper routines for braid words.
"""


def braidWidth(word):
    if word:
        return max( abs(w) for w in word ) + 1
    # Special case: For the empty word, we choose to return 1.
    return 1


def doubleBraid(word):
    doubled = []
    for w in word:
        doubled.extend( [ 2*w, 2*w - 1, 2*w + 1, 2*w ] )
    return doubled


#TODO This can be merged with doubleBraid() and generalised.
def quadBraid(word):
    quad = []
    for w in word:
        quad.extend( [ 4*w, 4*w - 1, 4*w - 2, 4*w - 3,
                      4*w + 1, 4*w, 4*w - 1, 4*w - 2,
                      4*w + 2, 4*w + 1, 4*w, 4*w - 1,
                      4*w + 3, 4*w + 2, 4*w + 1, 4*w ] )
    return quad
