"""
Draft file for using REAPR 
"""
from ast import literal_eval
import random
import subprocess
from sys import argv, stdout
from tempfile import NamedTemporaryFile
from timeit import default_timer
from regina import *
import snappy
from Expe.fileman import recordHardSphere, FileToLists, ListToFile, REAPR_code


def knoodleRaw(pd):
    """
    Runs Knoodle simplification and returns a list of the raw output.
    """
    with NamedTemporaryFile( mode='w+', encoding='utf-8' ) as knoodlePD:
        knoodlePD.write( REAPR_code(pd) )
        knoodlePD.flush()
        return subprocess.run(
                ["knoodlesimplify", "--simplify-level=6", knoodlePD.name],
                stderr=subprocess.PIPE ).stderr.splitlines()
    raise AssertionError( "knoodleRaw() should never reach this point" )


def UpDown(sig):
    """
    Apply UpDown and output the result in a python usable way, size, signature of the output
    and time of execution
    """
    l = knoodleRaw(sig)
    l = [x.decode("utf-8") for x in l]
    time = float(l[2].replace("s","").split()[1])
    outsig = l[3]
    size = int(l[4].split()[2])
    return size, outsig, time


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
    filename = "Expe/Output/Unknot/pd_unknot"
    pdList = [ line.rstrip() for line in FileToLists(filename) ]
    for pdString in pdList:
        pd = literal_eval(pdString)
        #TODO
        if True:
            for byteLine in knoodleRaw(pd):
                print( byteLine.decode() )
            break
#    total = int(argv[1])
#
#    try:
#        filename = str(argv[2])
#    except IndexError:
#        filename = "Expe/Output/Sphere/sig_sphere"
#
#    for i in range(total):
#        print("Finding hard sphere for updown number",i)
#        print()
#        FindHardUDSphere(filename)
#    print()
