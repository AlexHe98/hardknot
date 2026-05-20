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
    code = 'f := FreeGroup( "{}" );\ng := f / [ '.format(
            '", "'.join( generators.keys() ) )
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
    return code


if __name__ == "__main__":
    filepath = sys.argv[1]
    with open( filepath, 'r' ) as file:
        reginaFormat = file.readline().rstrip()
    print( gapFormat(reginaFormat) )
