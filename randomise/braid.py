"""
Randomise a given braid word.

Adapted from algorithms presented in "Learning to Unknot" by Sergei Gukov,
James Halverson, Fabian Ruehle and Piotr Sułkowski.
"""
from sys import argv
from regina import *
from aux.braid import braidWidth


def uniform( n, start=0 ):
    return start + RandomEngine.rand(n)


def randomStabilise(braid):
    """
    Performs a random stabilisation move on the given braid word.

    The braid word should be given as a list of nonzero integers. This
    routine directly modifies the given braid word.
    """
    side = uniform(2)
    randSign = (-1)**uniform(2)
    pos = uniform( 1 + len(braid) )
    if side == 0:
        # Stabilise on the right side of the braid.
        braid.insert( pos, randSign * braidWidth(braid) )
    else:
        # Stabilise on the left side of the braid.
        for i, s in enumerate(braid):
            if s > 0:
                braid[i] = s + 1
            else:
                braid[i] = s - 1
        braid.insert( pos, randSign )
    return


def randomMarkovMove(braid):
    """
    Performs a random Markov move on the given braid word.

    This routine modifies the given braid word directly.

    The Markov move is sampled as follows:
    --> With probability 0.25, we perform a stabilisation move.
    --> With probability 0.75, we perform a conjugation by a uniformly-sampled
        generator of the braid group on the current number of strands.

    Pre-condition:
    --> The given braid word is nonempty.
    """
    if uniform(4) == 0:
        randomStabilise(braid)
    else:
        # Conjugation.
        width = braidWidth(braid)
        randSign = (-1)**uniform(2)
        gen = randSign * uniform( width-1, start=1 )
        braid.insert( 0, gen )
        braid.append(-gen)
    return


def braidSlide(braid):
    """
    Cycles through the given braid word from a start position sampled
    uniformly at random, and performs the first "slide" move that it finds
    on the given braid.

    If no such "slide" move exists, then this routine does nothing.
    Otherwise, this routine modifies the given braid word directly.

    Pre-condition:
    --> The given braid word is nonempty.
    """
    start = uniform( len(braid) )
    if _braidSlideImpl( braid, start ):
        return

    # We didn't find a braid slide right away, so try cycling through the
    # rest of the braid word.
    pos = ( start + 1 ) % len(braid)
    while pos != start:
        if _braidSlideImpl( braid, pos ):
            return
        pos = ( pos + 1 ) % len(braid)
    return


def _braidSlideImpl( braid, pos ):
    r"""
    Tries to perform a "slide" move on the given braid word at the given
    position.

    One example of such a "slide" move is shown below (the X indicates that
    it does not matter whether the crossing is positive or negative):

                |   |   |       |   |   |
                 \ /    |       |    \ /
        pos       /     |       |     X
                 / \    |       |    / \
                |   \   |       |   /   |
                |    \ /         \ /    |
        pos+1   |     /   <--->   /     |
                |    / \         / \    |
                |   /   |       |   \   |
                 \ /    |       |    \ /
        pos+2     X     |       |     /
                 / \    |       |    / \
                |   |   |       |   |   |

    If no such "slide" move exists, then this routine does nothing to the
    given braid word, and simply returns False. Otherwise, this routine
    directly modifies the given braid word by the requested "slide" move, and
    then returns True.

    Pre-condition:
    --> pos >= 0
    --> pos < len(braid)
    """
    if len(braid) < 3:
        return
    index = [ (pos + i) % len(braid) for i in range(3) ]

    # Does a "slide" move exist?
    if abs( braid[index[0]] ) != abs( braid[index[2]] ):
        # No "slide" move.
        return False
    first = abs( braid[index[0]] )
    second = abs( braid[index[1]] )
    if abs( first - second ) == 1:
        # Possible "slide" move.
        if sign( braid[index[0]] ) == sign( braid[index[1]] ):
            # One example of a "slide" move that is available in this case:
            #
            #   |   |   |       |   |   |
            #    \ /    |       |    \ /
            #     /     |       |     X
            #    / \    |       |    / \
            #   |   \   |       |   /   |
            #   |    \ /         \ /    |
            #   |     /   <--->   /     |
            #   |    / \         / \    |
            #   |   /   |       |   \   |
            #    \ /    |       |    \ /
            #     X     |       |     /
            #    / \    |       |    / \
            #   |   |   |       |   |   |
            #
            newCrossings = []
            newCrossings.append(
                    sign( braid[index[2]] ) * second )
            newCrossings.append( braid[index[0]] )
            newCrossings.append( braid[index[1]] )
            for i in range(3):
                braid[index[i]] = newCrossings[i]
            return True
        elif sign( braid[index[1]] ) == sign( braid[index[2]] ):
            # One example of a "slide" move that is available in this case:
            #
            #   |   |   |       |   |   |
            #    \ /    |       |    \ /
            #     X     |       |     /
            #    / \    |       |    / \
            #   |   \   |       |   /   |
            #   |    \ /         \ /    |
            #   |     /   <--->   /     |
            #   |    / \         / \    |
            #   |   /   |       |   \   |
            #    \ /    |       |    \ /
            #     /     |       |     X
            #    / \    |       |    / \
            #   |   |   |       |   |   |
            #
            newCrossings = []
            newCrossings.append( braid[index[1]] )
            newCrossings.append( braid[index[2]] )
            newCrossings.append(
                    sign( braid[index[0]] ) * second )
            for i in range(3):
                braid[index[i]] = newCrossings[i]
            return True
        else:
            # No "slide" move.
            return False
    else:
        # No "slide" move.
        return False

    # Should never reach this point.
    raise RuntimeError()


def sign(crossing):
    """
    Returns the sign of the given braid word crossing.
    """
    if crossing > 0:
        return 1
    elif crossing < 0:
        return -1
    else:
        raise ValueError("A crossing cannot be 0.")


def simplify(braid):
    """
    Simplifies the given braid word by repeatedly removing inverses and
    destablising, until no further such simplifications are possible.

    If no simplifications are possible at all, then this routine leaves the
    given braid word untouched, and returns False. Otherwise, this routine
    applies the simplifications directly to the given braid word, and then
    returns True.
    """
    simplified = False
    simplifiedNow = True
    working = list(braid)
    while simplifiedNow:
        simplifiedNow = False
        if removeInverses(working):
            simplified = True
            simplifiedNow = True
        if destabilise(working):
            simplified = True
            simplifiedNow = True

    # If necessary, apply simplifications to the given braid word.
    if simplified:
        #NOTE This is a slightly bonkers use of list slicing.
        braid[:] = working
    return simplified


def removeInverses(braid):
    """
    Repeatedly removes inverses from the given braid word, until no further
    such removals are possible.

    If no such removals are possible at all, then this routine leaves the
    given braid word untouched, and returns False. Otherwise, this routine
    applies the removals directly to the given braid word, and then returns
    True.
    """
    simplified = False
    simplifiedNow = True
    while simplifiedNow:
        simplifiedNow = False
        pos = 0
        while len(braid) > 1 and pos < len(braid):
            if braid[pos] == -braid[pos-1]:
                # Cancel out 
                braid.pop(pos)
                braid.pop(pos-1)
                simplified = True
                simplifiedNow = True
            else:
                pos += 1
    return simplified


def destabilise(braid):
    """
    Repeatedly destabilises the given braid word, until no further such moves
    are possible.

    If no such moves are possible at all, then this routine leaves the given
    braid word untouched, and returns False. Otherwise, this routine applies
    the destablisation moves directly to the given braid word, and then
    returns True.
    """
    simplified = False
    simplifiedNow = True
    while braidWidth(braid) > 2 and simplifiedNow:
        simplifiedNow = False

        # Look for possible destabilisation on both the right and left sides
        # of the braid.
        doomed = [ braidWidth(braid) - 1, 1 ]
        count = [0,0]
        position = [None,None]
        for i, x in enumerate(braid):
            for side in range(2):
                if abs(x) == doomed[side]:
                    if count[side] == 0:
                        position[side] = i
                    count[side] += 1
        for side in range(2):
            if count[side] == 1:
                braid.pop( position[side] )
                simplified = True
                simplifiedNow = True
                if side == 0:
                    # We have destabilised on the right. The position we
                    # found on the left side (if any) might no longer be
                    # valid.
                    break
                else:
                    # We have destabilised on the left, so we need to relabel
                    # all the generators.
                    for i, x in enumerate(braid):
                        if x > 1:
                            braid[i] -= 1
                        elif x < -1:
                            braid[i] += 1
                        else:
                            raise ValueError()

    # Handle the special case where we have just one crossing.
    if len(braid) == 1:
        braid.pop()
        simplified = True
    return simplified


def randomBraid( minWidth, initBraid=[] ):
    """
    Generates a random braid word of width at least minWidth, such that the
    the closure of the returned braid is isotopic to the closure of the
    initBraid.
    """
    # Immediately stabilise until we get to the minimum width, and then try
    # to randomise.
    initBraid = list(initBraid) # Just to be safe, make a copy.
    while True:
        width = braidWidth(initBraid)
        if width >= minWidth:
            break
        randomStabilise(initBraid)
    movesToPerform = minWidth
    while True:
        braid = list(initBraid)
        for _ in range(movesToPerform):
            randomMarkovMove(braid)
            braidSlide(braid)
        simplify(braid)

        # Does the randomised braid word have enough width?
        if braidWidth(braid) < minWidth:
            # No. Try harder next time around.
            movesToPerform += 1
        else:
            return braid

    # Should never reach this point.
    raise RuntimeError()


if __name__ == "__main__":
    RandomEngine.reseedWithHardware()
    minWidth = int( argv[1] )
    initBraid = [ int(a) for a in argv[2:] ]
    print( randomBraid( minWidth, initBraid ) )
