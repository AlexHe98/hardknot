"""
Simplify group presentations using GAP.
"""
import sys
from timeit import default_timer
from regina import *
from sage.all import FreeGroup


def readGroupFromFile(readPath):
    with open( readPath, 'r' ) as file:
        numGenerators = None
        relations = []
        for line in file:
            if numGenerators is None:
                # This is the first line. Extract the number of generators.
                numGenerators = int( line.rstrip() )
            else:
                # Every other line encodes a relation.
                relations.append( line.rstrip() )
    return GroupPresentation( numGenerators, relations )


def convertToGap(reginaGroup):
    allGeneratorsString, allRelationsString =\
            reginaGroup.str()[2:-2].split(" | ")

    # Start with FreeGroup F over the correct number of generators.
    genParse = allGeneratorsString.split(" ")
    if genParse[-2] == "..":
        numGenerators = int( genParse[-1][1:] ) + 1
        genNames = [ "g{}".format(i) for i in range(numGenerators) ]
    else:
        numGenerators = len(genParse)
        genNames = genParse
    F = FreeGroup(numGenerators)
    gen = { genName: F.gen(i) for i, genName in enumerate(genNames) }

    # Parse the relations into a form which we can use to quotient F.
    relationStrings = allRelationsString.split(", ")
    relations = []
    for r in relationStrings:
        allTerms = []
        for termString in r.split(" "):
            parse = termString.split("^")
            term = gen[ parse.pop(0) ]
            if parse:
                # Raise to the appropriate power.
                term = term ** int( parse[0] )
            allTerms.append(term)
        rel = allTerms[0]
        for t in allTerms[1:]:
            rel = rel * t
        relations.append(rel)
    return F / relations


if __name__ == "__main__":
    readPath = sys.argv[1]
    gp = readGroupFromFile(readPath)

    # Try to simplify using GAP.
    G = convertToGap(gp)
    print(G)
    P = G.gap().PresentationFpGroup()
    print(P)
    print()
    print( "Attempting to simplify..." )
    sys.stdout.flush()
    start = default_timer()
    P.TzGoGo()
    print( "Done! Time: {:.6f}".format( default_timer() - start ) )
    print(P)
