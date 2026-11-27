"""
Construct candidate hard unknot diagrams using a scheme with 4 parallel sets
of strands.
"""
from regina import *
import snappy
from timeit import default_timer
from sys import argv, stdout
from aux.braid import braidWidth, quadBraid
from impl.overlay import overlayBraids
from impl.pd import PDBuilder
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
    return _parallel4PDImpl(overlaidBraid)


def _parallel4PDImpl(braid):
    # Crossings coming from the braid word are indexed in the same order as
    # their corresponding elements in the braid word. We then have 38
    # additional crossings to realise the 4-parallel-strands construction.
    braidCrossings = len(braid)
    totalCrossings = braidCrossings + 38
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
            # through some of the 38 extra crossings.
            if currentThread == 0:
                builder.overForwards(braidCrossings+9)
                builder.overForwards(braidCrossings+8)
                builder.overForwards(braidCrossings+7)
                builder.overForwards(braidCrossings+6)
                builder.underForwards(braidCrossings+5)
                builder.underForwards(braidCrossings+4)
                builder.underForwards(braidCrossings+3)
                builder.underForwards(braidCrossings+2)

                # We now want to traverse upwards along thread 7.
                downwards = False
                currentThread = 7
            elif currentThread == 1:
                builder.underForwards(braidCrossings+17)
                builder.underForwards(braidCrossings+16)
                builder.underForwards(braidCrossings+15)
                builder.underForwards(braidCrossings+14)
                builder.overBackwards(braidCrossings+13)
                builder.overBackwards(braidCrossings+12)
                builder.overBackwards(braidCrossings+11)
                builder.overBackwards(braidCrossings+10)
                builder.underForwards(braidCrossings+37)
                builder.overForwards(braidCrossings+36)
                builder.overForwards(braidCrossings+34)
                builder.overForwards(braidCrossings+26)
                builder.overForwards(braidCrossings+27)
                builder.overForwards(braidCrossings+28)
                builder.overForwards(braidCrossings+29)
                builder.underBackwards(braidCrossings+30)
                builder.underBackwards(braidCrossings+31)
                builder.underBackwards(braidCrossings+32)
                builder.underBackwards(braidCrossings+33)

                # We now want to traverse upwards along thread 3.
                downwards = False
                currentThread = 3
            elif currentThread == 2:
                builder.overForwards(braidCrossings+25)
                builder.overForwards(braidCrossings+24)
                builder.overForwards(braidCrossings+23)
                builder.overForwards(braidCrossings+22)
                builder.underForwards(braidCrossings+21)
                builder.underForwards(braidCrossings+20)
                builder.underForwards(braidCrossings+19)
                builder.underForwards(braidCrossings+18)
                builder.underForwards(braidCrossings+35)
                builder.underForwards(braidCrossings+36)

                # We now want to traverse upwards along thread 5.
                downwards = False
                currentThread = 5
            elif currentThread == 3:
                builder.underForwards(braidCrossings+33)
                builder.underForwards(braidCrossings+32)
                builder.underForwards(braidCrossings+31)
                builder.underForwards(braidCrossings+30)
                builder.overBackwards(braidCrossings+29)
                builder.overBackwards(braidCrossings+28)
                builder.overBackwards(braidCrossings+27)
                builder.overBackwards(braidCrossings+26)
                builder.overBackwards(braidCrossings+34)
                builder.overBackwards(braidCrossings+36)
                builder.underBackwards(braidCrossings+37)
                builder.overForwards(braidCrossings+10)
                builder.overForwards(braidCrossings+11)
                builder.overForwards(braidCrossings+12)
                builder.overForwards(braidCrossings+13)
                builder.underBackwards(braidCrossings+14)
                builder.underBackwards(braidCrossings+15)
                builder.underBackwards(braidCrossings+16)
                builder.underBackwards(braidCrossings+17)

                # We now want to traverse upwards along thread 1.
                downwards = False
                currentThread = 1
            elif currentThread == 4:
                builder.underBackwards(braidCrossings+34)
                builder.overBackwards(braidCrossings+35)
                builder.overBackwards(braidCrossings+37)

                # We now want to traverse upwards along thread 6.
                downwards = False
                currentThread = 6
            elif currentThread == 5:
                builder.underBackwards(braidCrossings+36)
                builder.underBackwards(braidCrossings+35)
                builder.underBackwards(braidCrossings+18)
                builder.underBackwards(braidCrossings+19)
                builder.underBackwards(braidCrossings+20)
                builder.underBackwards(braidCrossings+21)
                builder.overBackwards(braidCrossings+22)
                builder.overBackwards(braidCrossings+23)
                builder.overBackwards(braidCrossings+24)
                builder.overBackwards(braidCrossings+25)

                # We now want to traverse upwards along thread 2.
                downwards = False
                currentThread = 2
            elif currentThread == 6:
                builder.overForwards(braidCrossings+37)
                builder.overForwards(braidCrossings+35)
                builder.underForwards(braidCrossings+34)

                # We now want to traverse upwards along thread 4.
                downwards = False
                currentThread = 4
            elif currentThread == 7:
                builder.underBackwards(braidCrossings+2)
                builder.underBackwards(braidCrossings+3)
                builder.underBackwards(braidCrossings+4)
                builder.underBackwards(braidCrossings+5)
                builder.overBackwards(braidCrossings+6)
                builder.overBackwards(braidCrossings+7)
                builder.overBackwards(braidCrossings+8)
                builder.overBackwards(braidCrossings+9)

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
            # of the 38 extra crossings.
            if currentThread == 0:
                builder.underBackwards(braidCrossings+9)
                builder.overForwards(braidCrossings+17)
                builder.underBackwards(braidCrossings+25)
                builder.overForwards(braidCrossings+33)
                builder.underBackwards(braidCrossings+26)
                builder.overBackwards(braidCrossings+18)
                builder.underBackwards(braidCrossings+10)
                builder.overBackwards(braidCrossings+2)
                builder.overForwards(braidCrossings)

                # We now want to traverse downwards along thread 6.
                downwards = True
                currentThread = 6
            elif currentThread == 1:
                builder.underBackwards(braidCrossings+8)
                builder.overForwards(braidCrossings+16)
                builder.underBackwards(braidCrossings+24)
                builder.overForwards(braidCrossings+32)
                builder.underBackwards(braidCrossings+27)
                builder.overBackwards(braidCrossings+19)
                builder.underBackwards(braidCrossings+11)
                builder.overBackwards(braidCrossings+3)
                builder.underBackwards(braidCrossings)

                # We now want to traverse downwards along thread 7.
                downwards = True
                currentThread = 7
            elif currentThread == 2:
                builder.underBackwards(braidCrossings+7)
                builder.overForwards(braidCrossings+15)
                builder.underBackwards(braidCrossings+23)
                builder.overForwards(braidCrossings+31)
                builder.underBackwards(braidCrossings+28)
                builder.overBackwards(braidCrossings+20)
                builder.underBackwards(braidCrossings+12)
                builder.overBackwards(braidCrossings+4)
                builder.overForwards(braidCrossings+1)

                # We now want to traverse downwards along thread 4.
                downwards = True
                currentThread = 4
            elif currentThread == 3:
                builder.underBackwards(braidCrossings+6)
                builder.overForwards(braidCrossings+14)
                builder.underBackwards(braidCrossings+22)
                builder.overForwards(braidCrossings+30)
                builder.underBackwards(braidCrossings+29)
                builder.overBackwards(braidCrossings+21)
                builder.underBackwards(braidCrossings+13)
                builder.overBackwards(braidCrossings+5)
                builder.underBackwards(braidCrossings+1)

                # We now want to traverse downwards along thread 5.
                downwards = True
                currentThread = 5
            elif currentThread == 4:
                builder.overBackwards(braidCrossings+1)
                builder.overForwards(braidCrossings+4)
                builder.underForwards(braidCrossings+12)
                builder.overForwards(braidCrossings+20)
                builder.underForwards(braidCrossings+28)
                builder.overBackwards(braidCrossings+31)
                builder.underForwards(braidCrossings+23)
                builder.overBackwards(braidCrossings+15)
                builder.underForwards(braidCrossings+7)

                # We now want to traverse downwards along thread 2.
                downwards = True
                currentThread = 2
            elif currentThread == 5:
                builder.underForwards(braidCrossings+1)
                builder.overForwards(braidCrossings+5)
                builder.underForwards(braidCrossings+13)
                builder.overForwards(braidCrossings+21)
                builder.underForwards(braidCrossings+29)
                builder.overBackwards(braidCrossings+30)
                builder.underForwards(braidCrossings+22)
                builder.overBackwards(braidCrossings+14)
                builder.underForwards(braidCrossings+6)

                # We now want to traverse downwards along thread 3.
                downwards = True
                currentThread = 3
            elif currentThread == 6:
                builder.overBackwards(braidCrossings)
                builder.overForwards(braidCrossings+2)
                builder.underForwards(braidCrossings+10)
                builder.overForwards(braidCrossings+18)
                builder.underForwards(braidCrossings+26)
                builder.overBackwards(braidCrossings+33)
                builder.underForwards(braidCrossings+25)
                builder.overBackwards(braidCrossings+17)
                builder.underForwards(braidCrossings+9)

                # We now want to traverse downwards along thread 0.
                downwards = True
                currentThread = 0
            elif currentThread == 7:
                builder.underForwards(braidCrossings)
                builder.overForwards(braidCrossings+3)
                builder.underForwards(braidCrossings+11)
                builder.overForwards(braidCrossings+19)
                builder.underForwards(braidCrossings+27)
                builder.overBackwards(braidCrossings+32)
                builder.underForwards(braidCrossings+24)
                builder.overBackwards(braidCrossings+16)
                builder.underForwards(braidCrossings+8)

                # We now want to traverse downwards along thread 1.
                downwards = True
                currentThread = 1

        # Are we done?
        if downwards and currentThread == 0:
            break
    # End of traversal loop.
    builder.finalClean()
    return builder.pd()
