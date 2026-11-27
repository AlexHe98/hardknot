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
from Expe.composite import attemptHardComposite
from Expe.fileman import recordHardDiagram
from Expe.unknot import attemptHardUnknot


def randomHardUnknot( workers, attempts = 1, verbose=True ):
    """
    Randomly generate a candidate for a hard unknot diagram.

    Since generating the desired hard diagram often requires many attempts
    and a significant amount of time, it is often helpful to run this routine
    with multiple concurrent worker processes. It may also be helpful to
    regularly print progress updates using verbose mode (which is switched on
    by default).
    """
    start = default_timer()
    if verbose:
        prev = start
    total = 0
    processed = 0
    unfinished = dict()
    maxSize = 2*workers
    msg = "Time: {:.6f}. Generated: {}. Processed: {}."
    with Pool( processes=workers ) as pool:
        # Sample random prime knots, overlay, apply the knob-and-bite
        # construction, and check whether this leads to a (potential) hard
        # unknot diagram.
        for _ in range(maxSize):
            unfinished[total] = pool.apply_async(attemptHardUnknot, args = (attempts, ))
            total += 1
        while unfinished:
            if len(unfinished) < maxSize:
                unfinished[total] = pool.apply_async(attemptHardUnknot, args = (attempts, ))
                total += 1

            # Check for new results.
            nowFinished = set()
            for i in unfinished:
                try:
                    output = unfinished[i].get( timeout=0.001 )
                except TimeoutError:
                    pass
                else:
                    # Got a new result!
                    nowFinished.add(i)
                    processed += 1

                    # Is it the hard diagram we want?
                    if output is not None:
                        names, compPD = output
                        i#comp = snappy.Link(compPD)
                        print( msg.format(
                            default_timer() - start, total, processed ) )
                        print()
                        return names, compPD, default_timer() - start, total, processed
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

    # Should never reach this point.
    raise RuntimeError()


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
        names, pd , temps, tot, processed = randomHardUnknot(workers, attempts)
        recordHardDiagram("Expe/Output/Unknot/", "_unknot",pd, processed, temps, tot, names)
    print()
    print()

