"""
Generate hard diagrams of composite knots, and record the data in
experiments/Output/Composite/

From the top-level directory `../`, run
```
regina-python gendata/hard_composite.py --help
```
to display a help message which explains how to use this script.
"""
from argparse import ArgumentParser
from os import cpu_count

# Make sure this script can find local modules.
from pathlib import Path
import sys
try:
    PARENT_DIR = str(Path(__file__).resolve().parents[1])
except NameError:
    pass
else:
    if PARENT_DIR not in sys.path:
        sys.path.insert(0, PARENT_DIR)
from ancil.fileman import recordHardDiagram
from genrand.composite import randomHardComposite


_NUM_SUMMANDS = 2
_DESCRIPTION = "Try to generate hard diagrams of composite knots by " +\
        "randomly composing prime knots using the folding braid  " +\
        "construction, and record the data in " +\
        "experiments/Output/Composite/"
_TOTAL_HELP = "The total number of hard composite knot diagrams to generate"
_ATTEMPTS_HELP = "The number of simplification attempts to use to check " +\
        "whether a candidate diagram is hard"
_WORKERS_HELP = "The number of parallel worker processes to use to " +\
        "generate and check candidate diagrams. If this optional " +\
        "argument is omitted, then the program defaults to using " +\
        "`os.cpu_count() - 1` workers"


if __name__ == "__main__":
    parser = ArgumentParser(description=_DESCRIPTION)

    # Positional arguments.
    parser.add_argument(
            "total", metavar="<total>", action="store", type=int,
            help=_TOTAL_HELP )
    parser.add_argument(
            "attempts", metavar="<attempts>", action="store", type=int,
            help=_ATTEMPTS_HELP )
    parser.add_argument(
            "workers", metavar="<workers>", action="store", type=int,
            nargs="?", default=cpu_count() - 1,
            help=_WORKERS_HELP )

    # Run hard composite knot generation with requested parameters.
    args = parser.parse_args()
    print( "{} workers.".format(args.workers) )
    print()
    for i in range(args.total):
        print()
        print("Generation of composite", i)
        names, pd, temps, tot, processed, ignored_ = randomHardComposite(
                _NUM_SUMMANDS, args.workers, args.attempts)
        recordHardDiagram("experiments/Output/Composite/", "_composite",
                          pd, processed, temps, tot, names)
    print()
