"""
Usage:
--- hard_composite.py <total> <attempts>
--- hard_composite.py <total> <attempts> <workers>

Try to generate <total> hard diagrams of the unknot by randomly composing
prime knots using the folding braid construction on <workers> parallel threads
with <attempts> simplification attempts; if <workers> is omitted, then this
script will default to using `os.cpu_count() - 1`. Write the PD codes in a
file, the names of the knots, signature, and other data in other files of
experiments/Output/Composite/
"""
from argparse import ArgumentParser
from os import cpu_count
import sys

# Make sure this script can find local modules.
from pathlib import Path
try:
    PARENT_DIR = str(Path(__file__).resolve().parents[1])
except NameError:
    pass
else:
    if PARENT_DIR not in sys.path:
        sys.path.insert(0, PARENT_DIR)
from aux.fileman import recordHardDiagram
from genrand.composite import randomHardComposite


_NUM_SUMMANDS = 2
_DESCRIPTION = "Try to generate hard diagrams of the unknot by randomly " +\
        "composing prime knots using the folding braid construction, and " +\
        "record the data in experiments/Output/Composite/"


if __name__ == "__main__":
    parser = ArgumentParser(description=_DESCRIPTION)

    # Positional arguments.
    parser.add_argument(
            "total", metavar="<total>", action="store", type=int,
            help="The total number of hard composite knot diagrams to " +\
                    "generate" )
    parser.add_argument(
            "attempts", metavar="<attempts>", action="store", type=int,
            help="The number of simplification attempts to use to check " +\
                    "whether a candidate diagram is hard" )
    parser.add_argument(
            "workers", metavar="<workers>", action="store", type=int,
            nargs="?",
            help="The number of parallel worker processes to use to " +\
                    "generate and check candidate diagrams. If this " +\
                    "optional argument is omitted, then the program " +\
                    "defaults to using os.cpu_count() - 1 workers")

    #TODO
    args = parser.parse_args()
    #TODO Wheels are off!
    total = int(sys.argv[1])
    attempts = int(sys.argv[2])
    try:
        workers = int(sys.argv[3])
    except IndexError:
        workers = cpu_count() - 1
    print( "{} workers.".format(workers) )
    print()

    for i in range(total):
        print()
        print("Generation of composite", i)
        names, pd , temps, tot, processed, ignored_ = randomHardComposite(
                _NUM_SUMMANDS, workers, attempts)
        recordHardDiagram("experiments/Output/Composite/", "_composite",
                          pd, processed, temps, tot, names)
    print()

