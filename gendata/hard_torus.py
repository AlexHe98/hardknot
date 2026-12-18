"""
Usage:
--- hard_torus.py <total> <attempts> <workers>/<source file>

Try to generate <total> tough triangulations of solid torus by trying <attempts> time
on the complement on a hard diagram of the unknot. If <source file> is provided it 
is done on a random signature of the file. Otherwise, it should be a number <workers> of workers
which will to create such a diagram first. All data is recorded in experiments/Output/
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
from aux.fileman import FileSize, FileToLists
from aux.fileman import knotSigToTri, recordHardDiagram, recordHardTorus
from genrand.unknot import randomHardUnknot


NUM_SUMMANDS = 2
_DESCRIPTION = "Try to generate tough triangulations of the solid torus " +\
        "by construction knot exteriors from hard diagrams of the unknot."
_FILE_HELP = "TODO"
_WORKERS_HELP = "TODO"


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
    parser = ArgumentParser()

    # Mode.
    modeGroup = parser.add_argument_group(title="mode")
    exclusiveModes = modeGroup.add_mutually_exclusive_group(required=True)
    exclusiveModes.add_argument(
            "-f", "--file",
            action="store", dest="sig",
            nargs=1, metavar="<source_file>",
            help=_FILE_HELP )
    exclusiveModes.add_argument(
            "-w", "--workers", type=int,
            action="store", dest="workers",
            nargs=1, metavar="<workers>",
            help=_WORKERS_HELP )

    #
    args = parser.parse_args()
    #TODO
    if True:
        print(args)
    #TODO
#    total = int(sys.argv[1])
#    attempts = int(sys.argv[2])
#   
#    try:
#        filename = None
#        workers = int(sys.argv[3])
#    except ValueError:
#        filename = str(sys.argv[3])
#        
#    if filename is not None:
#        S = FileToLists(filename)
#        for i in range(total):  
#            print("Generation of hard solid torus", i)
#
#            generated = False
#            start = default_timer()
#            tries = 0
#            while not generated:
#                index = random.randint(0,len(S)-1)
#                sig = S[index]
#                for _ in range(attempts):
#                    tries += 1
#                    T = attemptHardComplement(sig)
#                    if T is not None:
#                        end = default_timer()
#                        recordHardTorus(
#                                "experiments/Output/Torus/", "_torus",
#                                T, index, tries, end-start, "from_file",
#                                end-start)
#                        generated = True
#                        break
#                if T is None:
#                    with open(
#                            "experiments/Output/Torus/fail_torus",
#                            "a") as file:
#                        file.write(str(index+1)+" "+str(attempts)+"\n")
#
#    else:
#        for i in range(total):
#            print()
#            print("Generation of hard solid torus", i)
#            generated = False
#            
#            start = default_timer()
#            tries = 0
#    
#            while not generated:
#                print("attempt hard unknot diagram")
#                names, pd, time, generated, processed, ignored_ =\
#                        randomHardUnknot(NUM_SUMMANDS, workers, attempts)
#                
#                recordHardDiagram(
#                        "experiments/Output/Unknot/", "_unknot", pd,
#                        processed, time, generated, names)
#                index = FileSize("experiments/Output/Unknot/data_unknot")-1
#                for _ in range(attempts):
#                    tries += 1
#                    T = attemptHardComplement(Link.fromPD(pd).knotSig())
#                    if T is not None:
#                        end = default_timer()
#                        recordHardTorus(
#                                "experiments/Output/Torus/", "_torus",
#                                T, index, tries, end-start-time,
#                                "from_scratch", end-start)
#                        generated = True
#                        break
#                if T is None:
#                    with open(
#                            "experiments/Output/Torus/fail_torus",
#                            "a") as file:
#                        file.write(str(index+1)+" "+str(attempts)+"\n")
#    
#    print()
