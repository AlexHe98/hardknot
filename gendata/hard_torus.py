"""
Generate tough triangulations of the solid torus by constructing knot
exteriors from hard diagrams of the unknot, and record the data in
experiments/Output/Torus/

From the top-level directory `../`, run
```
regina-python gendata/hard_torus.py --help
```
to display a help message which explains how to use this script.
"""
from argparse import ArgumentParser
import random
from timeit import default_timer
from regina import *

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
from ancil.fileman import FileSize, FileToLists
from ancil.fileman import knotSigToTri, recordHardDiagram, recordHardTorus
from genrand.unknot import randomHardUnknot


NUM_SUMMANDS = 2
_DESCRIPTION = "Try to generate tough triangulations of the solid torus " +\
        "by constructing knot exteriors from hard diagrams of the " +\
        "unknot, and record the data in experiments/Output/Torus/"
_TOTAL_HELP = "The total number of tough solid torus triangulations to " +\
        "generate"
_ATTEMPTS_HELP = "The number of times the knot exterior construction " +\
        "should be attempted on each individual hard diagram of the unknot"
_FILE_HELP = "If <source_file> is provided, the hard diagrams of the " +\
        "unknot are selected randomly from the knot/link signatures in " +\
        "the given file (which should consist of precisely one such " +\
        "signature per line)"
_WORKERS_HELP = "If <workers> is provided, the hard diagrams are " +\
        "generated on the fly using <workers> parallel worker processes"


def attemptHardComplement(sig, tough_cap=25):
    """
    Attempt to get a hard complement from the knot/link signature sig,
    performing tough_cap iterations of simplify() to certify toughness.
    """
    T = knotSigToTri(sig)
    simplified = False
    while T.size() >= 2:
        simplified = T.simplify()
        if not simplified:
            broken = False
            for _ in range(tough_cap):
                if T.simplify():
                    broken = True
                    break
            if not broken :
                return T
    return None


if __name__ == "__main__":
    parser = ArgumentParser(description=_DESCRIPTION)

    # Positional arguments.
    parser.add_argument(
            "total", metavar="<total>", action="store", type=int,
            help=_TOTAL_HELP)
    parser.add_argument(
            "attempts", metavar="<attempts>", action="store", type=int,
            help=_ATTEMPTS_HELP)

    # Mode.
    modeGroup = parser.add_argument_group(title="mode")
    exclusiveModes = modeGroup.add_mutually_exclusive_group(required=True)
    exclusiveModes.add_argument(
            "-f", "--file", action="store", dest="source_file",
            metavar="<source_file>", help=_FILE_HELP )
    exclusiveModes.add_argument(
            "-w", "--workers", type=int, action="store", dest="workers",
            metavar="<workers>", help=_WORKERS_HELP )

    # Run tough solid torus generation with requested parameters.
    args = parser.parse_args()
    if args.source_file is not None:
        S = FileToLists(args.source_file)
        for i in range(args.total):  
            print("Generation of hard solid torus", i)

            generated = False
            start = default_timer()
            tries = 0
            while not generated:
                index = random.randint(0,len(S)-1)
                sig = S[index]
                for _ in range(args.attempts):
                    tries += 1
                    T = attemptHardComplement(sig)
                    if T is not None:
                        end = default_timer()
                        recordHardTorus(
                                "experiments/Output/Torus/", "_torus",
                                T, index, tries, end-start, "from_file",
                                end-start)
                        generated = True
                        break
                if T is None:
                    with open(
                            "experiments/Output/Torus/fail_torus",
                            "a") as file:
                        file.write(str(index+1)+" "+str(args.attempts)+"\n")
    elif args.workers is not None:
        for i in range(args.total):
            print()
            print("Generation of hard solid torus", i)
            generated = False
            
            start = default_timer()
            tries = 0
    
            while not generated:
                print("attempt hard unknot diagram")
                names, pd, time, generated, processed, ignored_ =\
                        randomHardUnknot(
                                NUM_SUMMANDS, args.workers, args.attempts)
                
                recordHardDiagram(
                        "experiments/Output/Unknot/", "_unknot", pd,
                        processed, time, generated, names)
                index = FileSize("experiments/Output/Unknot/data_unknot")-1
                for _ in range(args.attempts):
                    tries += 1
                    T = attemptHardComplement(Link.fromPD(pd).knotSig())
                    if T is not None:
                        end = default_timer()
                        recordHardTorus(
                                "experiments/Output/Torus/", "_torus",
                                T, index, tries, end-start-time,
                                "from_scratch", end-start)
                        generated = True
                        break
                if T is None:
                    with open(
                            "experiments/Output/Torus/fail_torus",
                            "a") as file:
                        file.write(str(index+1)+" "+str(args.attempts)+"\n")
    else:
        raise AssertionError(
                "gendata/hard_torus should never reach this point" )
    print()
