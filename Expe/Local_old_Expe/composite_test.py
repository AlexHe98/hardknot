"""
composite_test.py w t att

Try to generate t  hard diagram of a composite knot by randomly composing
prime knots using the overlaying construction on w workers with att
simplification attempts.
"""
from sys import argv, stdout
from timeit import default_timer
from multiprocessing import Pool, TimeoutError
import snappy
from regina import *
from Expe.composite import attemptHardComposite
from math import sqrt
from simplify import simplifyLevel


def randomHardComposite( numSummands, workers, attempts, verbose=True ):
    """
    Randomly generate a hard diagram of a composite knot by repeatedly
    composing n random prime knots, where n = numSummands, with n attempts.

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
        # Generate random composite knots, overlay, and check whether this
        # leads to a hard diagram.
        for _ in range(maxSize):
            unfinished[total] = pool.apply_async(
                    attemptHardComposite, args = (numSummands, attempts, ) )
            total += 1
        while unfinished:
            if len(unfinished) < maxSize:
                unfinished[total] = pool.apply_async(
                        attemptHardComposite, args = (numSummands, attempts, ) )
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
                        comp = snappy.Link(compPD)
                        #print( msg.format(default_timer() - start, total, processed ) )
                        #print()
                        return names, compPD, comp, processed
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
    workers = int( argv[1] )
    total = int(argv[2])
    attempts = int(argv[3])
    print( "{} summands. {} workers.".format( 2 , workers ) )
    print()
    avg = 0
    var = 0
    total_true = 0
    var_true = 0
    tmp_var_true =0
    for i in range(total):
        if i % 10 == 0:
            print(i)
        names, pd, comp, processed = randomHardComposite( 2 , workers, attempts )
        avg += processed
        var += processed*processed
        tmp_var_true += processed
        if simplifyLevel( Link.fromPD(pd) ) == None:
            var_true += tmp_var_true*tmp_var_true
            tmp_var_true = 0
            total_true +=1
    avg, avg_true = avg/total, avg/total_true
    if total>1:
        var = sqrt(total/(total -1)*((var/total)-(avg*avg)))
        var_true = sqrt(total_true/(total_true -1)*((var_true/total_true)-(avg_true*avg_true)))

    print(avg, var)
    print("Truly phard:", total_true, avg_true, var_true)

    # View the knot diagram using the PLink viewer.
    #NOTE This doesn't seem to work on all machines.
    #comp.view().window.mainloop()

    # Print knot signature.
    i#print( Link.fromPD(pd).knotSig() )
