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
