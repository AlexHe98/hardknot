"""
Helper routines for braid words.
"""


def braidWidth(word):
    return max( abs(w) for w in word ) + 1
