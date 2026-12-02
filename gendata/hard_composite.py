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
from genrand.composite import randomHardComposite
from aux.fileman import recordHardDiagram


NUM_SUMMANDS = 2


if __name__ == "__main__":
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
                NUM_SUMMANDS, workers, attempts)
        recordHardDiagram("experiments/Output/Composite/", "_composite",
                          pd, processed, temps, tot, names)
    print()

