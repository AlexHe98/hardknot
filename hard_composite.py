"""
Usage:
--- hard_composite.py <total> <attempts>
--- hard_composite.py <total> <attempts> <workers>

Try to generate <total> hard diagrams of the unknot by randomly composing
prime knots using the folding braid construction on <workers> parallel threads
with <attempts> simplification attempts; if <workers> is omitted, then this
script will default to using `os.cpu_count() - 1`. Write the PD codes in a
file, the names of the knots, signature, and other data in other files of
Expe/Output/Composite/
"""
from multiprocessing import Pool, TimeoutError
from os import cpu_count
from sys import argv, stdout
from timeit import default_timer
from regina import *
import snappy
from genrand.composite import randomHardComposite
from Expe.fileman import recordHardDiagram


NUM_SUMMANDS = 2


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
        print("Generation of composite", i)
        names, pd , temps, tot, processed, ignored_ = randomHardComposite(
                NUM_SUMMANDS, workers, attempts)
        recordHardDiagram("Expe/Output/Composite/", "_composite",
                          pd, processed, temps, tot, names)
    print()

