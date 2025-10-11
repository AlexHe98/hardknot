"""
Helper routines for braid words.
"""


def braidWidth(word):
    if word:
        return max( abs(w) for w in word ) + 1
    return 0
