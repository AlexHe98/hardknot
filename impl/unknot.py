"""
Construct candidate hard diagrams of unknots using the knob and bite
construction.
"""
from sys import argv, stdout
from timeit import default_timer
from regina import *
import snappy
from ancil.braid import braidWidth, doubleBraid
from impl.overlay import overlayBraids
from impl.pd import PDBuilder
from simplify import simplifyLevel


def attemptHardUnknot(simpAttempts=1, cycleBraids=False):
    """
    Attempt to construct a hard unknot by randomly sampling two prime knots
    and then applying the knob and bite construction.

    The algorithm repeatedly performs "rounds" of heuristic simplification
    until it goes through a round which fails to reduce the number of
    crossings. Each round consists of simpAttempts iterations of SnapPy's
    global knot simplification. After all of these rounds, it then attempts
    exhaustive simplification, which either certifies hardness or leads to a
    smaller diagram; in the latter case, if the number of crossings is still
    positive, this routine starts over again with the repeated rounds of
    heuristic simplification.

    If all of this simplification eventually leads to the trivial diagram,
    then this routine simply returns None. Otherwise, this routine returns
    the resulting nontrivial knot diagram, which is necessarily certified to
    be hard.
    """
    # Randomly sample some knots to compose together.
    knots = snappy.HTLinkExteriors(cusps=1)
    sample = [ knots.random() for _ in range(2) ]
    summands = [ k.link() for k in sample ]
    braids = [ k.braid_word() for k in summands ]

    # If requested, cycle the braids so that a "leftmost crossing" (i.e., a
    # crossing between the two leftmost strands) appears as late as possible.
    if cycleBraids:
        braids, unprocessedBraids = [], braids
        for oldBraid in unprocessedBraids:
            # Find the longest run of non-leftmost crossings, and cycle the
            # braid so that this run appears at the beginning.
            runEndIndices = ( i for i, s in enumerate(oldBraid)
                             if s in {1, -1} )
            firstRunEndIndex = next( runEndIndices, None )
            if firstRunEndIndex is None:
                # We have no leftmost crossings at all, so there's nothing
                # for us to do here.
                braids.append(oldBraid)
                continue
            maxRunStartIndex = 0
            maxRunLength = 0
            runStartIndex = firstRunEndIndex + 1
            runEndIndex = next( runEndIndices, None )
            while runEndIndex is not None:
                runLength = runEndIndex - runStartIndex
                if runLength > maxRunLength:
                    maxRunStartIndex = runStartIndex
                    maxRunLength = runLength
                runStartIndex = runEndIndex + 1
                runEndIndex = next( runEndIndices, None )
            runLength = firstRunEndIndex + len(oldBraid) - runStartIndex
            if runLength > maxRunLength:
                if runStartIndex == len(oldBraid):
                    maxRunStartIndex = 0
                else:
                    maxRunStartIndex = runStartIndex
            braids.append(
                    oldBraid[maxRunStartIndex:] +
                    oldBraid[:maxRunStartIndex] )

    # Try composing.
    pd = knobAndBitePD(*braids)
    candidateDiagram = snappy.Link(pd)
    simplified = True
    while simplified:
        simplified = False
        for _ in range(simpAttempts):
            simplified = candidateDiagram.simplify("global") or simplified
        if not simplified:
            # This is an exhaustive search using non-increasing Reidemeister
            # moves together with strictly decreasing strand pickup moves.
            # Therefore when this fails to produce a smaller diagram (and
            # hence returns None), we know that we exit this loop with a
            # diagram which either has 0 crossings or is certified to be a
            # hard unknot.
            tryHarder = simplifyLevel( Link.fromPD(
                candidateDiagram.PD_code( min_strand_index=1 ) ) )
            if tryHarder is not None:
                simplified = True
                candidateDiagram = snappy.Link( tryHarder.pdData() )

    # Do we get an interesting diagram?
    if len(candidateDiagram) > 0:
        # Yes! We have a "hard" diagram of the unknot.
        newPD = candidateDiagram.PD_code( min_strand_index=1 )
        return tuple( [ k.name() for k in sample ] ), newPD
    
    # No, we did not find a "hard" diagram.
    return None


def knobAndBitePD( firstBraid, secondBraid ):
    """
    Returns a PD code for the knot constructed using the knob and bite
    construction with the given braids.
    """
    braids = [ firstBraid, secondBraid ]
    widths = [ 2 * braidWidth(b) for b in braids ]
    strands = [ (0,ii) for ii in range( widths[0] ) ]

    # overlayBraids() populates the strands list.
    overlaidBraid = overlayBraids( *[ doubleBraid(b) for b in braids ] )
    return _knobAndBitePDImpl(overlaidBraid)


def _knobAndBitePDImpl(braid):
    # Crossings coming from the braid word are indexed in the same order as
    # their corresponding elements in the braid word. We then have 9
    # additional crossings to realise the knob and bite construction.
    braidCrossings = len(braid)
    totalCrossings = braidCrossings + 9
    builder = PDBuilder(totalCrossings)

    # Traverse "threads" of the braid. (Here we use the word "thread" to
    # distinguish them from "strands" of the knot diagram.)
    currentThread = 0
    downwards = True
    while True:     # Loop to traverse threads.
        if downwards:
            # Traverse currentThread downwards.
            for i in range(braidCrossings):
                s = braid[i]

                # We have reached a crossing that exchanges threads
                # (|s| - 1) and |s|.
                if s > 0:
                    # Positive crossing.
                    if currentThread == s - 1:
                        builder.underForwards(i)
                        currentThread += 1
                    elif currentThread == s:
                        builder.overBackwards(i)
                        currentThread -= 1
                elif s < 0:
                    # Negative crossing.
                    if currentThread == -s - 1:
                        builder.overForwards(i)
                        currentThread += 1
                    elif currentThread == -s:
                        builder.underForwards(i)
                        currentThread -= 1
                else:
                    raise ValueError()

            # We have now traversed all the way down to the bottom of the
            # braid. Before we continue traversing, we might need to go
            # through some of the 9 extra crossings.
            if currentThread == 0:
                builder.overForwards(braidCrossings+4)
                builder.overForwards(braidCrossings+3)
                builder.underForwards(braidCrossings+2)
                builder.underForwards(braidCrossings+1)

                # We now want to traverse upwards along thread 3.
                downwards = False
                currentThread = 3
            elif currentThread == 1:
                builder.underForwards(braidCrossings+8)
                builder.underForwards(braidCrossings+7)
                builder.overBackwards(braidCrossings+6)
                builder.overBackwards(braidCrossings+5)

                # We now want to traverse upwards along thread 2.
                downwards = False
                currentThread = 2
            elif currentThread == 2:
                builder.overForwards(braidCrossings+5)
                builder.overForwards(braidCrossings+6)
                builder.underBackwards(braidCrossings+7)
                builder.underBackwards(braidCrossings+8)

                # We now want to traverse upwards along thread 1.
                downwards = False
                currentThread = 1
            elif currentThread == 3:
                builder.underBackwards(braidCrossings+1)
                builder.underBackwards(braidCrossings+2)
                builder.overBackwards(braidCrossings+3)
                builder.overBackwards(braidCrossings+4)

                # We now want to traverse upwards along thread 0.
                downwards = False
                currentThread = 0
        else:
            # Traverse currentThread upwards.
            for i in range( braidCrossings - 1, -1, -1 ):
                s = braid[i]

                # We have reached a crossing that exchanges threads
                # (|s| - 1) and |s|.
                if s > 0:
                    # Positive crossing.
                    if currentThread == s - 1:
                        builder.overForwards(i)
                        currentThread += 1
                    elif currentThread == s:
                        builder.underBackwards(i)
                        currentThread -= 1
                elif s < 0:
                    # Negative crossing.
                    if currentThread == -s - 1:
                        builder.underBackwards(i)
                        currentThread += 1
                    elif currentThread == -s:
                        builder.overBackwards(i)
                        currentThread -= 1
                else:
                    raise ValueError()

            # We have now traversed all the way up to the top of the braid.
            # Before we continue traversing, we might need to go through some
            # of the 9 extra crossings.
            if currentThread == 0:
                builder.underBackwards(braidCrossings+4)
                builder.overForwards(braidCrossings+8)
                builder.underBackwards(braidCrossings+5)
                builder.overBackwards(braidCrossings+1)
                builder.overForwards(braidCrossings+0)

                # We now want to traverse downwards along thread 2.
                downwards = True
                currentThread = 2
            elif currentThread == 1:
                builder.underBackwards(braidCrossings+3)
                builder.overForwards(braidCrossings+7)
                builder.underBackwards(braidCrossings+6)
                builder.overBackwards(braidCrossings+2)
                builder.underBackwards(braidCrossings+0)

                # We now want to traverse downwards along thread 3.
                downwards = True
                currentThread = 3
            elif currentThread == 2:
                builder.overBackwards(braidCrossings+0)
                builder.overForwards(braidCrossings+1)
                builder.underForwards(braidCrossings+5)
                builder.overBackwards(braidCrossings+8)
                builder.underForwards(braidCrossings+4)

                # We now want to traverse downwards along thread 0.
                downwards = True
                currentThread = 0
            elif currentThread == 3:
                builder.underForwards(braidCrossings+0)
                builder.overForwards(braidCrossings+2)
                builder.underForwards(braidCrossings+6)
                builder.overBackwards(braidCrossings+7)
                builder.underForwards(braidCrossings+3)

                # We now want to traverse downwards along thread 1.
                downwards = True
                currentThread = 1

        # Are we done?
        if downwards and currentThread == 0:
            break
    # End of traversal loop.
    builder.finalClean()
    return builder.pd()


if __name__ == "__main__":
    numAttempts = int( argv[1] )
    referenceTime = default_timer()
    for _ in range(numAttempts):
        print( attemptHardUnknot() )
        currentTime = default_timer()
        print( "Time: {:.6f}".format( currentTime - referenceTime ) )
        referenceTime = currentTime
        print()
        stdout.flush()
