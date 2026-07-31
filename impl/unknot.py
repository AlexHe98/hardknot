"""
Construct candidate hard diagrams of unknots using the knob and bite
construction.
"""
from aux.braid import braidWidth, doubleBraid
from overlay import overlayBraids
from regina import *
import snappy
from timeit import default_timer
from sys import argv, stdout
from simplify import simplifyLevel
from impl.parallel4 import parallel4PD
from data.braid.lspace import randomPositiveBraid


#TODO Decide whether default for cycleBraids should be True or False.
def attemptHardUnknot(cycleBraids=False):
    """
    Attempt to construct a hard unknot by randomly sampling two prime knots
    and then applying the knob and bite construction.
    """
    # Randomly sample some positive braids to compose together.
    sampleNames = []
    braids = []
    for _ in range(2):
        name, posBraid = randomPositiveBraid()
        sampleNames.append(name)
        braids.append(posBraid)
#    # Randomly sample some knots to compose together.
##    knots = snappy.LinkExteriors(cusps=1)
#    knots = snappy.HTLinkExteriors(cusps=1)
#    sample = [ knots.random() for _ in range(2) ]
#    summands = [ k.link() for k in sample ]
#    braids = [ k.braid_word() for k in summands ]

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
#    pd = parallel4PD(*braids)
    pd = knobAndBitePD(*braids)
    candidateDiagram = snappy.Link(pd)
    simplified = True
    while simplified:
        simplified = candidateDiagram.simplify("global")
        if not simplified:
            tryHarder = simplifyLevel( Link.fromPD(
                candidateDiagram.PD_code( min_strand_index=1 ) ) )
            if tryHarder is not None:
                simplified = True
                candidateDiagram = snappy.Link( tryHarder.pdData() )

    # Do we get an interesting diagram?
    if len(candidateDiagram) > 0:
        # Yes! We have a "hard" diagram of the unknot.
        newPD = candidateDiagram.PD_code( min_strand_index=1 )
        #return tuple( [ k.name() for k in sample ] ), newPD
        return tuple(sampleNames), newPD
    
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
    return _knobAndBitePDImpl( overlaidBraid, strands, widths )


def _knobAndBitePDImpl( braid, threads, widths ):
    #TODO With the specific construction below, we should know exactly when
    #       the traversal of the knot is about to end, and so the book-keeping
    #       with the backtrack variable should be unnecessary.

    # Crossings coming from the braid word are indexed in the same order as
    # their corresponding elements in the braid word. We then have 9
    # additional crossings to realise the knob and bite construction.
    braidCrossings = len(braid)
    totalCrossings = braidCrossings + 9
    pd = [ [None,None,None,None] for _ in range(totalCrossings) ]
    overcrossingSwap = set()

    # Traverse "threads" of the braid. (Here we use the word "thread" to
    # distinguish them from "strands" of the knot diagram.)
    currentThread = 0
    totalStrands = 1
    downwards = True
    while True:     # Loop to traverse threads.
        backtrack = None
        if downwards:
            # Traverse currentThread downwards.
            for i in range(braidCrossings):
                s = braid[i]

                # We have reached a crossing that exchanges threads
                # (|s| - 1) and |s|.
                if s > 0:
                    # Positive crossing.
                    if currentThread == s - 1:
                        # Undercrossing strand.
                        pd[i][0] = totalStrands
                        totalStrands += 1
                        pd[i][2] = totalStrands
                        backtrack = (i,2)
                        currentThread += 1
                        # This strand is coming in from above, so the
                        # overcrossing strand won't need to be fixed
                        # later.
                    elif currentThread == s:
                        # Overcrossing strand.
                        # We assume for now that the undercrossing strand
                        # will come in from above, and we will fix this
                        # later if necessary.
                        pd[i][3] = totalStrands
                        totalStrands += 1
                        pd[i][1] = totalStrands
                        backtrack = (i,1)
                        currentThread -= 1
                elif s < 0:
                    # Negative crossing.
                    if currentThread == -s - 1:
                        # Overcrossing strand.
                        # We assume for now that the undercrossing strand
                        # will come in from above, and we will fix this
                        # later if necessary.
                        pd[i][1] = totalStrands
                        totalStrands += 1
                        pd[i][3] = totalStrands
                        backtrack = (i,3)
                        currentThread += 1
                    elif currentThread == -s:
                        # Undercrossing strand.
                        pd[i][0] = totalStrands
                        totalStrands += 1
                        pd[i][2] = totalStrands
                        backtrack = (i,2)
                        currentThread -= 1
                        # This strand is coming in from above, so the
                        # overcrossing strand won't need to be fixed
                        # later.
                else:
                    raise ValueError()

            # We have now traversed all the way down to the bottom of the
            # braid. Before we continue traversing, we might need to go
            # through some of the 9 extra crossings.
            if currentThread == 0:
                # Overcrossing strand at extra crossing 4.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 8, and we will fix this later if
                # necessary.
                i = braidCrossings + 4
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands

                # Overcrossing strand at extra crossing 3.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 7, and we will fix this later if
                # necessary.
                i = braidCrossings + 3
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands

                # Undercrossing strand at extra crossing 2.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 2
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands

                # Undercrossing strand at extra crossing 1.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 1
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                backtrack = (i,2)

                # We now want to traverse upwards along thread 3.
                downwards = False
                currentThread = 3
            elif currentThread == 1:
                # Undercrossing strand at extra crossing 8.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 8
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands

                # Undercrossing strand at extra crossing 7.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 7
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands

                # Overcrossing strand at extra crossing 6.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 2, and we will fix this later if
                # necessary.
                i = braidCrossings + 6
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands

                # Overcrossing strand at extra crossing 5.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 1, and we will fix this later if
                # necessary.
                i = braidCrossings + 5
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands
                backtrack = (i,1)

                # We now want to traverse upwards along thread 2.
                downwards = False
                currentThread = 2
            elif currentThread == 2:
                # Overcrossing strand at extra crossing 5.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 1, and we will fix this later if
                # necessary.
                i = braidCrossings + 5
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands

                # Overcrossing strand at extra crossing 6.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 2, and we will fix this later if
                # necessary.
                i = braidCrossings + 6
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands

                # Undercrossing strand at extra crossing 7.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 7
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overcrossingSwap.add(i)

                # Undercrossing strand at extra crossing 8.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 8
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overcrossingSwap.add(i)
                backtrack = (i,2)

                # We now want to traverse upwards along thread 1.
                downwards = False
                currentThread = 1
            elif currentThread == 3:
                # Undercrossing strand at extra crossing 1.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 1
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overcrossingSwap.add(i)

                # Undercrossing strand at extra crossing 2.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 2
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overCrossingSwap.add(i)

                # Overcrossing strand at extra crossing 3.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 7, and we will fix this later if
                # necessary.
                i = braidCrossings + 3
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands

                # Overcrossing strand at extra crossing 4.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 8, and we will fix this later if
                # necessary.
                i = braidCrossings + 4
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands
                backtrack = (i,1)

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
                        # Overcrossing strand.
                        # We assume for now that the undercrossing strand
                        # will come in from above, and we will fix this
                        # later if necessary.
                        pd[i][1] = totalStrands
                        totalStrands += 1
                        pd[i][3] = totalStrands
                        backtrack = (i,3)
                        currentThread += 1
                    elif currentThread == s:
                        # Undercrossing strand.
                        pd[i][0] = totalStrands
                        totalStrands += 1
                        pd[i][2] = totalStrands
                        backtrack = (i,2)
                        currentThread -= 1
                        # This strand is coming in from below, so we will
                        # need to fix the overcrossing strand later.
                        overcrossingSwap.add(i)
                elif s < 0:
                    # Negative crossing.
                    if currentThread == -s - 1:
                        # Undercrossing strand.
                        pd[i][0] = totalStrands
                        totalStrands += 1
                        pd[i][2] = totalStrands
                        backtrack = (i,2)
                        currentThread += 1
                        # This strand is coming in from below, so we will
                        # need to fix the overcrossing strand later.
                        overcrossingSwap.add(i)
                    elif currentThread == -s:
                        # Overcrossing strand.
                        # We assume for now that the undercrossing strand
                        # will come in from above, and we will fix this
                        # later if necessary.
                        pd[i][3] = totalStrands
                        totalStrands += 1
                        pd[i][1] = totalStrands
                        backtrack = (i,1)
                        currentThread -= 1
                else:
                    raise ValueError()

            # We have now traversed all the way up to the top of the braid.
            # Before we continue traversing, we might need to go through some
            # of the 9 extra crossings.
            if currentThread == 0:
                # Undercrossing strand at extra crossing 4.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 4
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overcrossingSwap.add(i)

                # Overcrossing strand at extra crossing 8.
                # We assume for now that the undercrossing strand will come in
                # from the bottom of thread 1, and we will fix this later if
                # necessary.
                i = braidCrossings + 8
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands

                # Undercrossing strand at extra crossing 5.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 5
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overcrossingSwap.add(i)

                # Overcrossing strand at extra crossing 1.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 2, and we will fix this later if
                # necessary.
                i = braidCrossings + 1
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands

                # Overcrossing strand at extra crossing 0.
                # We assume for now that the undercrossing strand will come in
                # from the top of thread 3, and we will fix this later if
                # necessary.
                i = braidCrossings + 0
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands
                backtrack = (i,3)

                # We now want to traverse downwards along thread 2.
                downwards = True
                currentThread = 2
            elif currentThread == 1:
                # Undercrossing strand at extra crossing 3.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 3
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overcrossingSwap.add(i)

                # Overcrossing strand at extra crossing 7.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 8, and we will fix this later if
                # necessary.
                i = braidCrossings + 7
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands

                # Undercrossing strand at extra crossing 6.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 6
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overcrossingSwap.add(i)

                # Overcrossing strand at extra crossing 2.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 3, and we will fix this later if
                # necessary.
                i = braidCrossings + 2
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands

                # Undercrossing strand at extra crossing 0.
                # We will need to adjust the overcrossing strand later.
                i = braidCrossings + 0
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                overcrossingSwap.add(i)
                backtrack = (i,2)

                # We now want to traverse downwards along thread 3.
                downwards = True
                currentThread = 3
            elif currentThread == 2:
                # Overcrossing strand at extra crossing 0.
                # We assume for now that the undercrossing strand will come in
                # from the top of thread 3, and we will fix this later if
                # necessary.
                i = braidCrossings + 0
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands

                # Overcrossing strand at extra crossing 1.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 2, and we will fix this later if
                # necessary.
                i = braidCrossings + 1
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands

                # Undercrossing strand at extra crossing 5.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 5
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands

                # Overcrossing strand at extra crossing 8.
                # We assume for now that the undercrossing strand will come in
                # from the bottom of thread 1, and we will fix this later if
                # necessary.
                i = braidCrossings + 8
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands

                # Undercrossing strand at extra crossing 4.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 4
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                backtrack = (i,2)

                # We now want to traverse downwards along thread 0.
                downwards = True
                currentThread = 0
            elif currentThread == 3:
                # Undercrossing strand at extra crossing 0.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 0
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands

                # Overcrossing strand at extra crossing 2.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 3, and we will fix this later if
                # necessary.
                i = braidCrossings + 2
                pd[i][1] = totalStrands
                totalStrands += 1
                pd[i][3] = totalStrands

                # Undercrossing strand at extra crossing 6.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 6
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands

                # Overcrossing strand at extra crossing 7.
                # We assume for now that the undercrossing strand will come in
                # from extra crossing 8, and we will fix this later if
                # necessary.
                i = braidCrossings + 7
                pd[i][3] = totalStrands
                totalStrands += 1
                pd[i][1] = totalStrands

                # Undercrossing strand at extra crossing 3.
                # No adjustment needed for the overcrossing strand.
                i = braidCrossings + 3
                pd[i][0] = totalStrands
                totalStrands += 1
                pd[i][2] = totalStrands
                backtrack = (i,2)

                # We now want to traverse downwards along thread 1.
                downwards = True
                currentThread = 1

        # Are we done?
        if downwards and currentThread == 0:
            # We are back to the start, so we need to backtrack and fix the
            # most recent strand.
            totalStrands -= 1
            pd[ backtrack[0] ][ backtrack[1] ] = 1

            # We might also need to fix some overcrossing strands.
            for i in overcrossingSwap:
                pd[i][1], pd[i][3] = pd[i][3], pd[i][1]

            # All done!
            return pd

    # End of traversal loop.
    # We should never reach this point.
    raise RuntimeError()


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
