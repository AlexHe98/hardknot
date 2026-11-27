"""
Usage:
--- hard_unknot.py <total> <attempts>
--- hard_unknot.py <total> <attempts> <workers>

Try to generate total hard diagram of the unknot by randomly composing prime
knots using the Knob and Bites construction on <workers> parallel threads with
<attempts> simplification attempts; if <workers> is omitted, then this script
will default to using `os.cpu_count() - 1`. Write the PD codes in a file, the
names of the knots, signature, and other data in other files of Expe/Output/Unknot/
"""
from multiprocessing import Pool, TimeoutError
from os import cpu_count
from sys import argv, stdout
from timeit import default_timer
from regina import *
import snappy
from Expe.fileman import recordHardDiagram
from genrand.unknot import randomHardUnknot


if __name__ == "__main__":
    total = int(argv[1])
    attempts = int(argv[2])
    try:
        workers = int( argv[3] )
    except IndexError:
        workers = cpu_count() - 1
    print( "{} workers.".format(workers) )
    print()

    for i in range(total):
        print()
        print("Generation of unknot", i)
        print()
        names, pd, temps, tot, processed, ignored_ = randomHardUnknot(
                workers, attempts)
        recordHardDiagram("Expe/Output/Unknot/", "_unknot",
                          pd, processed, temps, tot, names)
    print()
    print()

