"""
File to execute UpDown C algorithm and implementation to look 
for tough spheres with respect to Regina 8.
"""
from timeit import default_timer
import subprocess
from sys import argv, stdout
from regina import *
import snappy
from Expe.fileman import recordHardSphere, FileToLists
import random

def UpDownRaw(sig, filename=None):
    """
    run updown and either write the output in given file, or gives a list of the raw output
    """
    if filename is None:
        return subprocess.run(["./retria/updown", sig], stdout=subprocess.PIPE).stdout.splitlines()
    else :
        with open(filename,"a") as file:
            subprocess.run(["./retria/updown",sample("Expe/Output/Sphere/sig_sphere", sig, 512)], stdout=file)

def UpDown(sig):
    """
    Apply UpDown and output the result in a python usable way, size, signature of the output
    and time of execution
    """
    l = UpDownRaw(sig)
    l = [x.decode("utf-8") for x in l]
    time = float(l[2].replace("s","").split()[1])
    outsig = l[3]
    size = int(l[4].split()[2])
    return size, outsig, time

def certifyToughnessUD(tri, tough_cap = 25, ud_cap = 5):
    """
    Test whether T is tough by siplifying it until it becomes 
    trivial or survives tough_cap simplify in a row and then ud_cap 
    UpDown in a row.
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
                    size,sig,_ = UpDown(tri.sig())
                    if size < tri.size():
                        simplified = True
                        tri = Triangulation3().fromSig(sig)
                        break
                if not simplified:
                    print("tough")
                    return tri
    return None

def FindHardUDSphere(filename):
    """
    Try to find hard spheres for UpDown among the ones we know
    """
    tries = 0
    siglist = [x.replace("\n","") for x in FileToLists(filename)]
    generated = False

    start = default_timer()
    while not generated:
        index = random.randint(0, len(siglist)-1)
        print("Try {}, on triangulation {}".format(tries, index+1))
        tri = Triangulation3().fromSig(siglist[index])
        tri = certifyToughnessUD(tri)
        tries += 1
        if tri is not None:
            end = default_timer()
            generated = True
            recordHardSphere("Expe/Output/UpDown/","_updown",tri, index, tries, end-start, "find", end-start)
    return tri

if __name__ == "__main__":
    total = int(argv[1])

    try:
        filename = str(argv[2])
    except IndexError:
        filename = "Expe/Output/Sphere/sig_sphere"
    
    for i in range(total):
        print("Finding hard sphere for updown number",i)
        print()
        FindHardUDSphere(filename)
    print()
