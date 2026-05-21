"""
Write Regina fundamental group to file.
"""
import sys
from regina import *


if __name__ == "__main__":
    sig = sys.argv[1]
    try:
        writePath = sys.argv[2]
    except IndexError:
        writePath = None
    else:
        # Make sure we don't overwrite something that already exists.
        with open( writePath, 'x' ) as _:
            pass

    # Get a group presentation from Regina.
    #NOTE Regina's automatic group simplification can be slow!
    gp = Triangulation3(sig).group()
    data = "{}\n".format( gp.countGenerators() )
    for rel in gp.relations():
        data += "{}\n".format( rel.str() )
    if writePath is None:
        print(data)
    else:
        with open( writePath, 'w' ) as file:
            file.write(data)
