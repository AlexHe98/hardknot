"""
Convert between different string formats for group presentations.
"""
import sys


def gapFormat(reginaFormat):
    allGeneratorsString, allRelationsString = reginaFormat.split(" | ")
    generators = { gen: i + 1 for i, gen in
                  enumerate( allGeneratorsString.split(" ") ) }
    relationStrings = allRelationsString.split(", ")
    relations = []
    for r in relationStrings:
        relations.append( r.split(" ") )

    # Convert relations to GAP code.
    code = 'f := FreeGroup( "{}" );\n'.format(
            '", "'.join( generators.keys() ) )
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
    readPath = sys.argv[1]
    try:
        writePath = sys.argv[2]
    except IndexError:
        writePath = None
    else:
        # Make sure we don't overwrite something that already exists.
        with open( writePath, 'x' ) as _:
            pass
    with open( readPath, 'r' ) as file:
        reginaFormat = file.readline().rstrip()
    code = gapFormat(reginaFormat)
    if writePath is None:
        print(code)
    else:
        with open( writePath, 'w' ) as file:
            file.write(code)
