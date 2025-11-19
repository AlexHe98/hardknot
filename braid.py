"""
Helper routines for braid words.
"""


def braidWidth(word):
    if word:
        return max( abs(w) for w in word ) + 1
    # Special case: For the empty word, we choose to return 1.
    return 1
