"""
Attempt to generate a hard diagram of a composite knot.
"""
from impl.overlay import overlayPD
import snappy


def attemptHardComposite( numSummands, simpAttempts ):
    """
    Randomly samples numSummands prime knots, and attempts to build a hard
    diagram of the composite of these prime knots.

    The algorithm performs simpAttempts repetitions of SnapPy's global knot
    simplification. If this simplification leads to a diagram that is hard
    (see below for specifics on what this means), then this routine returns
    a pair consisting of the following items:
    (0) A tuple of the names of the prime summands.
    (1) A PD code for the hard diagram of the composite knot.

    Otherwise, this routine simply returns None.

    This routine considers a diagram to be hard if it satisfies the following
    conditions:
    --> Its number of crossings is greater than 1.25 times the total number
        of crossings in all the summands.
    --> The dual graph of the diagram has no 2-cycles, and hence the diagram
        "looks like" a prime knot.
    """
    # Randomly sample some knots to compose together.
    knots = snappy.HTLinkExteriors(cusps=1)
    sample = [ knots.random() for _ in range(numSummands) ]
    summands = [ k.link() for k in sample ]
    size = sum( [ len(k) for k in summands ] )
    braids = [ k.braid_word() for k in summands ]

    # Try composing.
    compPD = overlayPD(*braids)
    comp = snappy.Link(compPD)
    for _ in range(simpAttempts):
        comp.simplify('global')

    # Do we get an interesting diagram?
    if ( len(comp) > 1.25*size and
        len( list( comp.dual_graph().two_cycles() ) ) == 0 ):
        # Yes! We have a "hard" diagram of a composite knot.
        newPD = comp.PD_code( min_strand_index=1 )
        return tuple( [ k.name() for k in sample ] ), newPD
    
    # No, we did not find a "hard" diagram.
    return None
