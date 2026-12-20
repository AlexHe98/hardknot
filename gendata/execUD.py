"""
Use up-down simplification to look for Regina-8.0-tough 3-spheres.
"""
import random
import subprocess
import sys
from timeit import default_timer
from regina import *

# Make sure this script can find local modules.
from pathlib import Path
try:
    PARENT_DIR = str(Path(__file__).resolve().parents[1])
except NameError:
    pass
else:
    if PARENT_DIR not in sys.path:
        sys.path.insert(0, PARENT_DIR)
from ancil.fileman import FileToLists, recordHardSphere


DEFAULT_MAX23 = 128


def UpDownRaw(sig, max23, filename=None):
    """
    Run updown, and either write the output in given file or give a list of
    the raw output.
    """
    if filename is None:
        return subprocess.run(
                ["./retria/updown", sig, str(max23)],
                stdout=subprocess.PIPE).stdout.splitlines()
    else :
        with open(filename,"a") as file:
            subprocess.run(
                    ["./retria/updown",
                     sample("experiments/Output/Sphere/sig_sphere"),
                     sig,
                     str(max23)],
                    stdout=file)


def UpDown(sig, max23=DEFAULT_MAX23):
    """
    Run updown and output the size, isomorphism signature and execution time.
    """
    l = UpDownRaw(sig, max23)
    l = [x.decode("utf-8") for x in l]
    time = float(l[2].replace("s","").split()[1])
    outsig = l[3]
    size = int(l[4].split()[2])
    return size, outsig, time


def certifyToughnessUD(tri, max23=DEFAULT_MAX23, tough_cap=25, ud_cap=5):
    """
    Test whether tri is tough by simplifying it until it either becomes
    trivial, or survives tough_cap applications of simplify() in a row
    followed by ud_cap applications of UpDown() in a row.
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
                simplified = False
                for _ in range(ud_cap):
                    size,sig,_ = UpDown(tri.isoSig(),max23)
                    if size < tri.size():
                        simplified = True
                        tri = Triangulation3.fromSig(sig)
                        break
                if not simplified:
                    print("tough")
                    return tri
    return None


def FindHardUDSphere(filename, max23=DEFAULT_MAX23):
    """
    Try to find hard spheres for UpDown among the ones we know.
    """
    tries = 0
    siglist = [x.replace("\n","") for x in FileToLists(filename)]
    generated = False

    start = default_timer()
    while not generated:
        index = random.randint(0, len(siglist)-1)
        print("Try {}, on triangulation {}".format(tries, index+1))
        tri = Triangulation3.fromSig(siglist[index])
        tri = certifyToughnessUD(tri, max23)
        tries += 1
        if tri is not None:
            end = default_timer()
            generated = True
            if max23 == DEFAULT_MAX23:
                recordHardSphere(
                        "experiments/Output/UpDown/", "_updown", tri, index,
                        tries, end-start, "find", end-start)
            else:
                recordHardSphere(
                        "experiments/Output/UpDown/", "_updown", tri, index,
                        tries, end-start, "find_"+str(max23), end-start)
    return tri


def tryHardUDSphere(filename, num, attempts=10, max23=DEFAULT_MAX23):
    """
    Try to find hard spheres for UpDown among the ones we know
    """
    index = num - 1
    siglist = [x.replace("\n","") for x in FileToLists(filename)]
    sig = siglist[index]
    start = default_timer()
    for tries in range(attempts):
        print("Try {}, on triangulation {}".format(tries, index+1))
        tri = Triangulation3.fromSig(sig)
        tri = certifyToughnessUD(tri, max23)
        if tri is not None:
            end = default_timer()
            if max23 == DEFAULT_MAX23:
                recordHardSphere(
                        "experiments/Output/UpDown/", "_updown", tri, index,
                        tries+1, end-start, "try", end-start)
            else:
                recordHardSphere(
                        "experiments/Output/UpDown/", "_updown", tri, index,
                        tries+1, end-start, "try_"+str(max23), end-start)
            break
    return tri


if __name__ == "__main__":
    total = int(sys.argv[1])

    try:
        filename = str(sys.argv[2])
    except IndexError:
        filename = "experiments/Output/Sphere/sig_sphere"
    
    try:
        max23 = int(sys.argv[3])
    except IndexError:
        max23 = DEFAULT_MAX23

    try:
        index = int(sys.argv[4])
    except IndexError:
        index = None

    if index is not None:
        try:
            attempts = int(sys.argv[5])
        except IndexError:
            attempts = 10
        tryHardUDSphere(filename, index, attempts, max23)
        sys.exit()

    for i in range(total):
        print("Finding hard sphere for updown number",i)
        print()
        FindHardUDSphere(filename, max23)
    print()
