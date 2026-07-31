"""
Construct candidate hard unknot diagrams using a scheme with 4 parallel sets
of strands.
"""
from aux.braid import braidWidth, quadBraid
from overlay import overlayBraids
from regina import *
import snappy
from timeit import default_timer
from sys import argv, stdout
from simplify import simplifyLevel


def parallel4PD( firstBraid, secondBraid ):
    """
    Returns a PD code for the knot constructed using the parallel-4
    construction with the given braids.
    """
    braids = [ firstBraid, secondBraid ]
    widths = [ 2 * braidWidth(b) for b in braids ]
    strands = [ (0,ii) for ii in range( widths[0] ) ]
    overlaidBraid = overlayBraids( *[ quadBraid(b) for b in braids ] )
    return _parallel4PDImpl( overlaidBraid, strands, widths )


def _parallel4PDImpl( braid, threads, widths ):
    #TODO With the specific construction below, we should know exactly when
    #       the traversal of the knot is about to end, and so the book-keeping
    #       with the backtrack variable should be unnecessary.

    # Crossings coming from the braid word are indexed in the same order as
    # their corresponding elements in the braid word. We then have 9
    # additional crossings to realise the knob and bite construction.
    braidCrossings = len(braid)
    totalCrossings = braidCrossings + 39
    pd = [ [None,None,None,None] for _ in range(totalCrossings) ]
    overcrossingSwap = set()

    # Various helper functions for recording over- and undercrossings.
    def _overForwards(crossingNum):
        # Assume that the undercrossing strand will pass through "forwards"
        # (relative to an arbitrary orientation that we fix at the
        # beginning). We will fix this at the end if necessary.
        pd[crossingNum][1] = data["totalStrands"]
        data["totalStrands"] += 1
        pd[crossingNum][3] = data["totalStrands"]
        backtrack = ( crossingNum, 3 )
        return
    def _overBackwards(crossingNum):
        # Assume that the undercrossing strand will pass through "forwards"
        # (relative to an arbitrary orientation that we fix at the
        # beginning). We will fix this at the end if necessary.
        pd[crossingNum][3] = data["totalStrands"]
        data["totalStrands"] += 1
        pd[crossingNum][1] = data["totalStrands"]
        data["backtrack"] = ( crossingNum, 1 )
        return
    def _underForwards(crossingNum):
        # Overcrossing won't need to be fixed later.
        pd[crossingNum][0] = data["totalStrands"]
        data["totalStrands"] += 1
        pd[crossingNum][2] = data["totalStrands"]
        data["backtrack"] = ( crossingNum, 2 )
    def _underBackwards(crossingNum):
        # Overcrossing will need to be fixed later.
        pd[crossingNum][0] = data["totalStrands"]
        data["totalStrands"] += 1
        pd[crossingNum][2] = data["totalStrands"]
        overcrossingSwap.add(crossingNum)
        data["backtrack"] = ( crossingNum, 2 )

    # Traverse "threads" of the braid. (Here we use the word "thread" to
    # distinguish them from "strands" of the knot diagram.)
    currentThread = 0
    data = { "totalStrands": 1 }
    downwards = True
    while True:     # Loop to traverse threads.
        data["backtrack"] = None
        if downwards:
            # Traverse currentThread downwards.
            for i in range(braidCrossings):
                s = braid[i]

                # We have reached a crossing that exchanges threads
                # (|s| - 1) and |s|.
                if s > 0:
                    # Positive crossing.
                    if currentThread == s - 1:
                        _underForwards(i)
                        currentThread += 1
                    elif currentThread == s:
                        _overBackwards(i)
                        currentThread -= 1
                elif s < 0:
                    # Negative crossing.
                    if currentThread == -s - 1:
                        _overForwards(i)
                        currentThread += 1
                    elif currentThread == -s:
                        _underForwards(i)
                        currentThread -= 1
                else:
                    raise ValueError()

            # We have now traversed all the way down to the bottom of the
            # braid. Before we continue traversing, we might need to go
            # through some of the 39 extra crossings.
            if currentThread == 0:
                _overForwards(braidCrossings+9)
                _overForwards(braidCrossings+8)
                _overForwards(braidCrossings+7)
                _overForwards(braidCrossings+6)
                _underForwards(braidCrossings+5)
                _underForwards(braidCrossings+4)
                _underForwards(braidCrossings+3)
                _underForwards(braidCrossings+2)

                # We now want to traverse upwards along thread 7.
                downwards = False
                currentThread = 7
            elif currentThread == 1:
                _underForwards(braidCrossings+17)
                _underForwards(braidCrossings+16)
                _underForwards(braidCrossings+15)
                _underForwards(braidCrossings+14)
                _overBackwards(braidCrossings+13)
                _overBackwards(braidCrossings+12)
                _overBackwards(braidCrossings+11)
                _overBackwards(braidCrossings+10)

                # We now want to traverse upwards along thread 6.
                downwards = False
                currentThread = 6
            elif currentThread == 2:
                _overForwards(braidCrossings+25)
                _overForwards(braidCrossings+24)
                _overForwards(braidCrossings+23)
                _overForwards(braidCrossings+22)
                _underForwards(braidCrossings+21)
                _underForwards(braidCrossings+20)
                _underForwards(braidCrossings+19)
                _underForwards(braidCrossings+18)

                # We now want to traverse upwards along thread 5.
                downwards = False
                currentThread = 5
            elif currentThread == 3:
                _underForwards(braidCrossings+33)
                _underForwards(braidCrossings+32)
                _underForwards(braidCrossings+31)
                _underForwards(braidCrossings+30)
                _overBackwards(braidCrossings+29)
                _overBackwards(braidCrossings+28)
                _overBackwards(braidCrossings+27)
                _overBackwards(braidCrossings+26)

                # We now want to traverse upwards along thread 4.
                downwards = False
                currentThread = 4
            elif currentThread == 4:
                _overForwards(braidCrossings+26)
                _overForwards(braidCrossings+27)
                _overForwards(braidCrossings+28)
                _overForwards(braidCrossings+29)
                _underBackwards(braidCrossings+30)
                _underBackwards(braidCrossings+31)
                _underBackwards(braidCrossings+32)
                _underBackwards(braidCrossings+33)

                # We now want to traverse upwards along thread 3.
                downwards = False
                currentThread = 3
            elif currentThread == 5:
                _underBackwards(braidCrossings+18)
                _underBackwards(braidCrossings+19)
                _underBackwards(braidCrossings+20)
                _underBackwards(braidCrossings+21)
                _overBackwards(braidCrossings+22)
                _overBackwards(braidCrossings+23)
                _overBackwards(braidCrossings+24)
                _overBackwards(braidCrossings+25)

                # We now want to traverse upwards along thread 2.
                downwards = False
                currentThread = 2
            elif currentThread == 6:
                _overForwards(braidCrossings+10)
                _overForwards(braidCrossings+11)
                _overForwards(braidCrossings+12)
                _overForwards(braidCrossings+13)
                _underBackwards(braidCrossings+14)
                _underBackwards(braidCrossings+15)
                _underBackwards(braidCrossings+16)
                _underBackwards(braidCrossings+17)

                # We now want to traverse upwards along thread 1.
                downwards = False
                currentThread = 1
            elif currentThread == 7:
                _underBackwards(braidCrossings+2)
                _underBackwards(braidCrossings+3)
                _underBackwards(braidCrossings+4)
                _underBackwards(braidCrossings+5)
                _overBackwards(braidCrossings+6)
                _overBackwards(braidCrossings+7)
                _overBackwards(braidCrossings+8)
                _overBackwards(braidCrossings+9)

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
                        _overForwards(i)
                        currentThread += 1
                    elif currentThread == s:
                        _underBackwards(i)
                        currentThread -= 1
                elif s < 0:
                    # Negative crossing.
                    if currentThread == -s - 1:
                        _underBackwards(i)
                        currentThread += 1
                    elif currentThread == -s:
                        _overBackwards(i)
                        currentThread -= 1
                else:
                    raise ValueError()

            # We have now traversed all the way up to the top of the braid.
            # Before we continue traversing, we might need to go through some
            # of the 39 extra crossings.
            if currentThread == 0:
                _underBackwards(braidCrossings+9)
                _overForwards(braidCrossings+17)
                _underBackwards(braidCrossings+25)
                _overForwards(braidCrossings+33)
                _overForwards(braidCrossings+38)
                _underBackwards(braidCrossings+37)
                _overForwards(braidCrossings+36)
                _overForwards(braidCrossings+34)
                _underBackwards(braidCrossings+28)
                _overBackwards(braidCrossings+20)
                _underBackwards(braidCrossings+12)
                _overBackwards(braidCrossings+4)
                _overForwards(braidCrossings+1)

                # We now want to traverse downwards along thread 4.
                downwards = True
                currentThread = 4
            elif currentThread == 1:
                _underBackwards(braidCrossings+8)
                _overForwards(braidCrossings+16)
                _underBackwards(braidCrossings+24)
                _overForwards(braidCrossings+32)
                _underBackwards(braidCrossings+35)
                _underBackwards(braidCrossings+34)
                _underBackwards(braidCrossings+27)
                _overBackwards(braidCrossings+19)
                _underBackwards(braidCrossings+11)
                _overBackwards(braidCrossings+3)
                _underBackwards(braidCrossings)

                # We now want to traverse downwards along thread 7.
                downwards = True
                currentThread = 7
            elif currentThread == 2:
                _underBackwards(braidCrossings+7)
                _overForwards(braidCrossings+15)
                _underBackwards(braidCrossings+23)
                _overForwards(braidCrossings+31)
                _overBackwards(braidCrossings+35)
                _underBackwards(braidCrossings+36)
                _overForwards(braidCrossings+37)
                _underBackwards(braidCrossings+38)
                _underBackwards(braidCrossings+26)
                _overBackwards(braidCrossings+18)
                _underBackwards(braidCrossings+10)
                _overBackwards(braidCrossings+2)
                _overForwards(braidCrossings)

                # We now want to traverse downwards along thread 6.
                downwards = True
                currentThread = 6
            elif currentThread == 3:
                _underBackwards(braidCrossings+6)
                _overForwards(braidCrossings+14)
                _underBackwards(braidCrossings+22)
                _overForwards(braidCrossings+30)
                _underBackwards(braidCrossings+29)
                _overBackwards(braidCrossings+21)
                _underBackwards(braidCrossings+13)
                _overBackwards(braidCrossings+5)
                _underBackwards(braidCrossings+1)

                # We now want to traverse downwards along thread 5.
                downwards = True
                currentThread = 5
            elif currentThread == 4:
                _overBackwards(braidCrossings+1)
                _overForwards(braidCrossings+4)
                _underForwards(braidCrossings+12)
                _overForwards(braidCrossings+20)
                _underForwards(braidCrossings+28)
                _overBackwards(braidCrossings+34)
                _overBackwards(braidCrossings+36)
                _underForwards(braidCrossings+37)
                _overBackwards(braidCrossings+38)
                _overBackwards(braidCrossings+33)
                _underForwards(braidCrossings+25)
                _overBackwards(braidCrossings+17)
                _underForwards(braidCrossings+9)

                # We now want to traverse downwards along thread 0.
                downwards = True
                currentThread = 0
            elif currentThread == 5:
                _underForwards(braidCrossings+1)
                _overForwards(braidCrossings+5)
                _underForwards(braidCrossings+13)
                _overForwards(braidCrossings+21)
                _underForwards(braidCrossings+29)
                _overBackwards(braidCrossings+30)
                _underForwards(braidCrossings+22)
                _overBackwards(braidCrossings+14)
                _underForwards(braidCrossings+6)

                # We now want to traverse downwards along thread 3.
                downwards = True
                currentThread = 3
            elif currentThread == 6:
                _overBackwards(braidCrossings)
                _overForwards(braidCrossings+2)
                _underForwards(braidCrossings+10)
                _overForwards(braidCrossings+18)
                _underForwards(braidCrossings+26)
                _underForwards(braidCrossings+38)
                _overBackwards(braidCrossings+37)
                _underForwards(braidCrossings+36)
                _overForwards(braidCrossings+35)
                _overBackwards(braidCrossings+31)
                _underForwards(braidCrossings+23)
                _overBackwards(braidCrossings+15)
                _underForwards(braidCrossings+7)

                # We now want to traverse downwards along thread 2.
                downwards = True
                currentThread = 2
            elif currentThread == 7:
                _underForwards(braidCrossings)
                _overForwards(braidCrossings+3)
                _underForwards(braidCrossings+11)
                _overForwards(braidCrossings+19)
                _underForwards(braidCrossings+27)
                _underForwards(braidCrossings+34)
                _underForwards(braidCrossings+35)
                _overBackwards(braidCrossings+32)
                _underForwards(braidCrossings+24)
                _overBackwards(braidCrossings+16)
                _underForwards(braidCrossings+8)

                # We now want to traverse downwards along thread 1.
                downwards = True
                currentThread = 1

        # Are we done?
        if downwards and currentThread == 0:
            # We are back to the start, so we need to backtrack and fix the
            # most recent strand.
            data["totalStrands"] -= 1
            pd[ data["backtrack"][0] ][ data["backtrack"][1] ] = 1

            # We might also need to fix some overcrossing strands.
            for i in overcrossingSwap:
                pd[i][1], pd[i][3] = pd[i][3], pd[i][1]

            # All done!
            return pd

    # End of traversal loop.
    # We should never reach this point.
    raise RuntimeError()
