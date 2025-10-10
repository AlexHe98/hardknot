"""
Generate interesting braids whose closures are unknotted.

Based on algorithms presented in "Learning to Unknot" by Sergei Gukov, James
Halverson, Fabian Ruehle and Piotr Sułkowski.
"""
from regina import *
from braid import braidWidth


def uniform( n, start=0 ):
    return start + RandomEngine.rand(n)


def randomMarkovMove(braid):
    """
    Performs a random Markov move on the given braid word.

    This routine modifies the given braid word directly.

    The Markov move is sampled as follows:
    --> With probability 0.5, we perform a stabilisation move.
    --> With probability 0.5, we perform a conjugation by a uniformly-sampled
        generator of the braid group on the current number of strands.

    Pre-condition:
    --> The given braid word is nonempty.
    """
    width = braidWidth(braid)
    randSign = (-1)**uniform(2)
    if uniform(2) == 0:
        # Stabilisation.
        braid.append( randSign*width )
    else:
        # Conjugation.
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


if __name__ == "__main__":
    braid = [1]
    print(braid)
    print()
    for _ in range(6):
        randomMarkovMove(braid)
        print(braid)
        braidSlide(braid)
        print(braid)
        print()
