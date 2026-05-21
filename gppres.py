"""
Convert between different string formats for group presentations.
"""
import sys
from regina import *


def gapFormat(reginaFormat):
    allGeneratorsString, allRelationsString = reginaFormat[2:-2].split(" | ")
    genParse = allGeneratorsString.split(" ")
    if genParse[-2] == "..":
        numGenerators = int( genParse[-1][1:] ) + 1
        generators = { "g{}".format(i): i + 1 for i in
                      range(numGenerators) }
        code = "f := FreeGroup({});\n".format(numGenerators)
    else:
        generators = { gen: i + 1 for i, gen in
                      enumerate( allGeneratorsString.split(" ") ) }
        code = 'f := FreeGroup( "{}" );\n'.format(
                '", "'.join( generators.keys() ) )
    relationStrings = allRelationsString.split(", ")
    relations = []
    for r in relationStrings:
        relations.append( r.split(" ") )

    # Convert relations to GAP code.
    code += "g := f / [ "
    gapRelations = []
    for rel in relations:
        gapTerms = []
        for term in rel:
            parse = term.split("^")
            gen = parse.pop(0)
            if parse:
                power = "^{}".format( parse[0] )
            else:
                power = ""
            gapTerms.append( "f.{}{}".format( generators[gen], power ) )
        gapRelations.append( "*".join(gapTerms) )
    code += ", ".join(gapRelations)
    code += " ];\n"

    # Simplify the presentation.
    code += "p := PresentationFpGroup(g);\n"
    code += "TzGoGo(p);\n"
    code += "Print(p);\n"
    return code


if __name__ == "__main__":
    sig = sys.argv[1]

    # Get a group presentation from Regina, and make sure it isn't just a
    # free group.
    #NOTE Regina's automatic group simplification can be slow!
    gp = Triangulation3(sig).group()
    if gp.countRelations() == 0:
        print(gp)
        sys.exit()

    # Create a GAP script to try to simplify the group.
    try:
        writePath = sys.argv[2]
    except IndexError:
        writePath = None
    else:
        # Make sure we don't overwrite something that already exists.
        with open( writePath, 'x' ) as _:
            pass

    # Convert Regina's string representation of the group into GAP code.
    code = gapFormat( gp.str() )
    if writePath is None:
        print(code)
    else:
        with open( writePath, 'w' ) as file:
            file.write(code)
