"""
Try to simplify links.
"""
from sys import argv
from timeit import default_timer
import snappy
from regina import *


def simplifyMonotonic(link):
    """
    Attempts to strictly monotonically simplify the given link, using both
    Reidemeister moves and strand-pickup moves.

    This routine never modifies the given link, and instead works on (and if
    it succeeds, then returns) a copy of the given link. If the given link
    contains any unlinked unknot components, then such components might be
    silently omitted from the returned link.

    Returns
        The simplified link, or None if this routine was not able to strictly
        reduce the number of crossings.
    """
    # Attempt Reidemeister moves.
    simplified = Link(link)
    if simplified.simplifyToLocalMinimum():
        return simplified

    # Attempt strand-pickup moves.
    simplified = snappy.Link( link.pdData() )
    if simplified.simplify('pickup'):
        return Link.fromPD( simplified.PD_code( min_strand_index=1 ) )

    # Nothing more we can do.
    return None


def simplifyLevel( link, threads=1 ):
    """
    Attempts to simplify the given link by performing all possible type III
    Reidemeister moves, and checking each resulting diagram for a monotonic
    simplification.

    Returns
        The simplified link, or None if this routine was not able to strictly
        reduce the number of crossings.
    """
    return simplifyWithHeight( link, 0, threads )


def simplifyWithHeight( link, height, threads=1 ):
    data = { "origSize": link.size(),
            "simplifiedSig": None }

    def checkForSimplification( _, foundLink ):
        if foundLink.size() < data["origSize"]:
            data["simplifiedSig"] = foundLink.isoSig()
            return True

        # Check for strand-pickup moves.
        simplified = snappy.Link( foundLink.pdData() )
        if ( simplified.simplify("pickup") and
            len(simplified) < data["origSize"] ):
            data["simplifiedSig"] = Link.fromPD(
                    simplified.PD_code( min_strand_index=1 ) ).sig()
            return True
        return False

    # Try all possible rewritings up to excess height 0, and check each one
    # for simplification via strand-pickup moves.
    if link.rewrite( height, threads, checkForSimplification ):
        return Link.fromSig( data["simplifiedSig"] )
    return None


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
    try:
        height = int( argv[2] )
    except IndexError:
        height = 0
    print()
    print( "Attempting to simplify {}-crossing link. Excess height {}.".format(
        link.size(), height ) )
    print()
    start = default_timer()
    ans = simplifyWithHeight( link, height )
    time = default_timer() - start
    if ans is None:
        out = "Failed to simplify!"
    else:
        out = "Simplified to: {}".format( ans.sig() )
    print( "Time: {:.6f}\n{}".format( time, out ) )
