"""
Usage:
--- hard_sphere.py <total> <method>
--- hard_sphere.py <total> <method> <source file>
--- hard_sphere.py <total> <method> <source file> <line number>

Try to generate <total> tough triangulations of the 3-sphere by trying attempts (5 by default) 
time to fill the complement of a tough solid torus using given <method>. The complement is chosen
to be the complement on a hard diagram of the unknot described by its signature. 
The signature is taken in <source file> if given, and is the one stored in line <line number> 
if provided too, otherwise it is random. If no <source file> is provided, generates 
a hard diagram of the unknot using "os.cpu_count() -1" workers by default. 
All data is recorded in experiments/Output/

Available methods are : trefoil, eight, torus, mirror, and random
Adding multi_ before any of these methods (e.g. multi_mirror) avoids getting stuck in loops if
GAP is not installed (otherwise GAP seems to work in all of our examples) by stopping the
meridian search if it takes too long (and records this in fail_sphere).
"""
from argparse import ArgumentParser
from multiprocessing import Pool, TimeoutError
from os import cpu_count
import random
from timeit import default_timer
from regina import *
import snappy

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
from aux.fileman import FileSize, FileToLists, knotSigToTri
from aux.fileman import recordHardDiagram, recordHardSphere, recordHardTorus
from gendata.hard_torus import attemptHardComplement
from genrand.unknot import randomHardUnknot
from glueknots import glueKnotExteriors


_USE_BOUNDARY_LOOP = False # flag for alternate algo for longitude/meridian
_VERBOSE = False # flag for verbose mode of glueKnotExteriors
_NUM_SUMMANDS = 2 # number of summands for randomHardUnknot()
_METHODS = ["torus", "trefoil", "eight", "mirror", "random"]
_DESCRIPTION = "Try to generate tough triangulations of the 3-sphere by " +\
        "filling a knot exterior using a tough solid torus, and record " +\
        "the data in experiments/Output/Sphere/"
_MULTI_HELP = "This option avoids getting stuck in loops if GAP is not " +\
        "installed (otherwise GAP seems to work in all of our examples) " +\
        "by stopping the meridian search if it takes too long (and " +\
        "records this in fail_sphere)"
_TOTAL_HELP = "The total number of tough 3-sphere triangulations to generate"
_METHOD_HELP = "The method used to select the knot exterior to be filled " +\
        "in with a tough solid torus. Available methods are: " +\
        ", ".join(_METHODS)
_FILE_HELP = "The file from which to read the isomorphism signature of " +\
        "the tough solid torus that will be used to perform the filling. " +\
        "If no <source_file> is provided, this program generates a hard " +\
        "unknot diagram using `os.cpu_count() - 1` worker processes, and " +\
        "takes the tough solid torus to be the knot exterior constructed " +\
        "from the generated diagram"
_LINE_HELP = "The (zero-based) line number of the <source_file> from " +\
        "which to read the knot/link signature of a hard unknot diagram. " +\
        "If no <line_number> is provided, this program chooses the line " +\
        "number randomly"


def fill_LayeredTorus(tri):
    """
    For tri a knot complement, fill the exterior with a solid torus
    swaping longitude and meridians
    """
    Fill = Triangulation3.fromSig("dHKcbcchas")
    return glueKnotExteriors(tri, Fill, _VERBOSE, _USE_BOUNDARY_LOOP)


def fill_Trefoil(tri):
    """
    For tri a knot complement, fill the exterior with a trefoil 
    complement swaping longitude and meridians
    """
    Fill = Triangulation3.fromSig("fLHPccdeeeqcieh")
    return glueKnotExteriors(tri, Fill, _VERBOSE, _USE_BOUNDARY_LOOP)


def fill_FigEight(tri):
    """
    For tri a knot complement, fill the exterior with a figure
    eight knot complement swaping longitude and meridians
    """
    Fill = Triangulation3.fromSig("kfLPfzQQdefghjiijjramkrqudaj")
    return glueKnotExteriors(tri, Fill, _VERBOSE, _USE_BOUNDARY_LOOP)


def fill_Mirror(tri):
    """
    For tri a knot complement, fill the complement with a copy
    of itself swaping longitude and meridians
    """
    return glueKnotExteriors(tri, tri, _VERBOSE, _USE_BOUNDARY_LOOP)


def fill_Random(tri, name=False):
    """
    For tri a knot complement, fill the complement with a copy
    of itself swaping longitude and meridians
    """

    knots = snappy.HTLinkExteriors(cusps=1)
    k = knots.random() #keep for name reccording
    K = k.link()
    #Convert into a Regina Link
    KPD = K.PD_code()
    KPD = [[i+1 for i in list(x)] for x in KPD]
    Kreg = Link.fromPD(KPD)
    Fill = knotSigToTri(Kreg.knotSig())
    if name :
        return ( glueKnotExteriors(tri, Fill, _VERBOSE, _USE_BOUNDARY_LOOP),
                k.name() )
    else:
        print(k.name())
        return glueKnotExteriors(tri, Fill, _VERBOSE, _USE_BOUNDARY_LOOP)


def certifyToughness(tri, tough_cap=25, furturHeuristic=False):
    """
    Test whether T is tough by siplifying it until it becomes 
    trivial or survives tough_cap simplify in a row.
    """
    simplified = False
    while tri.size() >= 2:
        simplified = tri.simplify()
        if not simplified:
            broken = False
            for _ in range(tough_cap):
                if tri.simplify():
                    broken = True
                    break
            if not broken :
                if not simplified:
                    return tri
    return None


def attemptHardSphere(tri, method, fillfun=None):
    """
    Try to generate a hard sphere from tri with the given method. 
    """
    T = Triangulation3(tri)
    if fillfun is None:
        if method == 0:
            fillfun = fill_LayeredTorus
        elif method == 1:
            fillfun = fill_Trefoil
        elif method == 2:
            fillfun = fill_FigEight
        elif method == 3:
            fillfun = fill_Mirror
        elif method == 4:
            fillfun = fill_Random 
        else : 
            print("No method, no filling given, nothing happened")
            return None
    S = fillfun(T)
    S = certifyToughness(S)
    return S


def attemptHardSphere_multi(sig, method, fillfun=None):
    """
    Try to generate a hard sphere from a triangulation signature with the
    given method. 

    Return the signature of the triangulation if successes.
    """
    #Signatures are compatible with multiprocesses

    T = Triangulation3.fromSig(sig)
    if fillfun is None:
        if method == 0:
            fillfun = fill_LayeredTorus
        elif method == 1:
            fillfun = fill_Trefoil
        elif method == 2:
            fillfun = fill_FigEight
        elif method == 3:
            fillfun = fill_Mirror
        elif method == 4:
            fillfun = fill_Random 
        else : 
            print("No method, no filling given, nothing happened")
            return None
    S = fillfun(T)
    S = certifyToughness(S)
    if S is None:
        return None
    return S.isoSig()


def applyMulti(tri, code, attempts, workers=1, verbose=False):
    """
    Tries to generate a tough sphere from a given triangulation signature by
    killing processes stuck in meridianLongitude() loop.
    """
    start = default_timer()
    prev = start
    total = 0
    processed = 0
    aborted = 0
    unfinished = dict()
    maxSize = 2*workers
    msg = "Time: {:.6f}. Generated: {}. Processed: {}."
    with Pool( processes=workers ) as pool:
        # Sample random prime knots, overlay, apply the knob-and-bite
        # construction, and check whether this leads to a (potential) hard
        # unknot diagram.
        for _ in range(maxSize):
            unfinished[total] = pool.apply_async(
                    attemptHardSphere_multi, args = (tri, code) )
            total += 1
        while unfinished:
            while len(unfinished) < maxSize:
                unfinished[total] = pool.apply_async(
                        attemptHardSphere_multi, args = (tri, code) )
                total += 1

            # Check for new results.
            nowFinished = set()
            for i in unfinished:
                try:
                    output = unfinished[i].get( timeout=0.01 )
                except TimeoutError:
                    if default_timer()-prev > 10:
                        #Kill process
                        nowFinished.add(i)
                        prev = default_timer()
                        processed +=1
                        aborted +=1
                else:
                    nowFinished.add(i)
                    processed += 1
                    if output is not None:
                        return output, processed, (aborted >= attempts)
            for i in nowFinished:
                del unfinished[i]

            # In verbose mode, print periodic updates.
            if verbose:
                time = default_timer()
                if time - prev > 10:
                    prev = time
                    print( msg.format(
                        time - start, total, processed ) )
                    stdout.flush()

            if processed > attempts :
                return None, processed, (aborted >= attempts)

    # Should never reach this point.
    raise RuntimeError()


if __name__ == "__main__":
    parser = ArgumentParser(description=_DESCRIPTION)

    # Multi option.
    parser.add_argument(
            "-m", "--multi", dest="multi", action="store_const",
            const=True, default=False, help=_MULTI_HELP)

    # Positional arguments.
    parser.add_argument(
            "total", metavar="<total>", action="store", type=int,
            help=_TOTAL_HELP)
    parser.add_argument(
            "method", metavar="<method>", action="store", choices=_METHODS,
            help=_METHOD_HELP)
    parser.add_argument(
            "source_file", metavar="<source_file>", action="store",
            nargs="?", default=None, help=_FILE_HELP)
    parser.add_argument(
            "line_number", metavar="<line_number>", action="store", type=int,
            nargs="?", default=None, help=_LINE_HELP)

    # Run tough 3-sphere generation with requested parameters.
    args = parser.parse_args()
    ATTEMPTS = 5
    lineIndex = args.line_number
    code = _METHODS.index(args.method)
    if args.source_file is not None:
        workers = 1
        Siglist = FileToLists(args.source_file)
        alea = (lineIndex is None)
        for i in range(args.total):  
            print("Generation of tough sphere", i)
            generated = False
            start = default_timer()
            tries = 0
            while not generated:
                if alea:
                    lineIndex = random.randint(0, len(Siglist)-1)
                sig = Siglist[lineIndex]
                if args.multi:
                    print("Generation {}: trying from {}, number of tries:{} ".format(i, lineIndex+1, tries))
                    try:
                        Ssig, processed, aborted = applyMulti(sig, code, ATTEMPTS, workers)
                    except RuntimeError:
                        Ssig, processed, aborted = None, ATTEMPTS, False
                    tries += processed
                    if Ssig is not None:
                        S = Triangulation3.fromSig(Ssig)
                        end = default_timer()
                        generated = True
                        recordHardSphere("experiments/Output/Sphere/", "_sphere", S, lineIndex, tries, end-start, args.method, end-start)
                        break
                    elif aborted :
                        with open("experiments/Output/Sphere/fail_sphere", "a") as file:
                            file.write(str(lineIndex+1)+" "+args.method+" "+str(ATTEMPTS)+"\n")
                else :
                    T = Triangulation3.fromSig(sig)
                    print("Generation {}: trying from {}, number of tries:{} ".format(i, lineIndex+1, tries))
                    for _ in range(ATTEMPTS):
                        tries += 1
                        S = attemptHardSphere(T, code)
                        if S is not None:
                            end = default_timer()
                            recordHardSphere("experiments/Output/Sphere/", "_sphere", S, lineIndex, tries, end-start, args.method, end-start)
                            generated = True
                            break
    else:
        workers = cpu_count() - 1
        for i in range(args.total):
            print()
            print("Generation of hard solid sphere", i)
            generated = False
            
            start = default_timer()
            tries = 0
    
            while not generated:
                print("attempt hard unknot diagram")
                names, pd, time, generated, processed, ignored_ = randomHardUnknot(
                        _NUM_SUMMANDS, workers, ATTEMPTS)
                
                recordHardDiagram("experiments/Output/Unknot/", "_unknot", pd, processed, time, generated, names)
                lineIndex = FileSize("experiments/Output/Unknot/data_unknot")-1 
                Tor = attemptHardComplement(Link.fromPD(pd).knotSig())
                while Tor is None:
                    Tor = attemptHardComplement(Link.fromPD(pd).knotSig())
                end = default_timer()
                recordHardTorus("experiments/Output/Torus/", "_torus", Tor, lineIndex, tries, end-start-time, "from_scratch", end-start)
                time = start-end
                lineIndex = FileSize("experiments/Output/Torus/data_torus")-1 
                for _ in range(10*ATTEMPTS):
                    tries += 1
                    S = attemptHardSphere(Tor, code)
                    if S is not None:
                        end = default_timer()
                        recordHardSphere("experiments/Output/Sphere/", "_sphere", S, lineIndex, tries, end-start-time, args.method+"_from_scratch", end-start)
                        generated = True
                        break
    
    print()
