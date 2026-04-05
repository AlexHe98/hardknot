"""
Try to simplify links by climbing out of wells.
"""
from sys import argv
import snappy
from regina import *


def simplifyUpDown( link, maxUp=-1, maxR3=-1 ):
    """
    Attempts to simplify the given link by making increasingly long sequences
    of upward Reidemeister moves, and then attempting to simplify back down.

    Parameters
        link    the link to simplify
        maxUp   the maximum number of consecutive upward type I/II
                Reidemeister moves to perform in a single "up" sequence. Note
                that this routine will attempt several "up" sequences of
                increasing lengths, and in particular may eventually pass
                through links with more than `size() + 2*maxUp` crossings. If
                this is -1, then a sensible default will be chosen.
        maxR3   the maximum number of consecutive type III Reidemeister moves
                to perform immediately after each "up" sequence. If this is
                -1, then a sensible default will be chosen.

    Returns
        True if and only if the number of crossings was strictly reduced.
    """
    #TODO
    raise NotImplementedError()


if __name__ == "__main__":
    link = Link.fromSig( argv[1] )
    #TODO
    raise NotImplementedError()
