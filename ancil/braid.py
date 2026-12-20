"""
Helper routines for braid words.
"""


def braidWidth(word):
    """
    Returns the number of strands of the braid described by the given word.
    """
    if word:
        return max( abs(w) for w in word ) + 1
    # Special case: For the empty word, we choose to return 1.
    return 1


def multiplyBraid( word, k ):
    """
    Multiplies the given braid word to give a braid on k*n strands, where n
    is the number of strands of the given braid.
    """
    ans = []
    for w in word:
        ans.extend( [ k*w + i - j
                     for i in range(k)
                     for j in range(k) ] )
    return ans


def doubleBraid(word):
    """
    Doubles the given braid word to give a braid on 2*n strands, where n is
    the number of strands of the given braid.
    """
    return multiplyBraid( word, 2 )


def quadBraid(word):
    """
    Quadruples the given braid word to give a braid on 4*n strands, where n
    is the number of strands of the given braid.
    """
    return multiplyBraid( word, 4 )
