"""
unknot_test.py w t att

Try to generate t hard diagram of the unknot by randomly composing
prime knots using the Knob and Bites construction on w workers with 
att simplification attempts. Write the PD codes in a file, the names
of the knots used and their signature in another, and the number
of diagrams generated and processed as well as the time in a third 
one.
"""
from timeit import default_timer
from sys import argv, stdout
from multiprocessing import Pool, TimeoutError
import snappy
from regina import *
from Expe.unknot import attemptHardUnknot
from Expe.composite import attemptHardComposite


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
            #unfinished[total] = pool.apply_async(attemptHardComposite, args = (2, attempts, ))
            total += 1
        while unfinished:
            if len(unfinished) < maxSize:
                unfinished[total] = pool.apply_async(attemptHardUnknot, args = (attempts, ))
                #unfinished[total] = pool.apply_async(attemptHardComposite, args = (2, attempts, ))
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
    workers = int( argv[1] )
    total = int(argv[2])
    attempts = int(argv[3])
    print( "{} workers.".format(workers) )
    print()


    #names, pd, comp = randomHardUnknot(workers, attempts)
    for i in range(total):
        print()
        print("Generation of unknot", i)
        print()
        #names, pd, comp = randomHardUnknot(workers, attempts)
        names, pd , temps, tot, processed = randomHardUnknot(workers, attempts)
        f1 = open("Expe/Output/diag_unknot","a")
        f1.write(str(pd)+"\n")
        f1.close()
        f2 = open("Expe/Output/names_unknot","a")
        f2.write(names[0]+","+names[1]+"\n")
        f2.close()
        f3 = open("Expe/Output/data_unknot","a")
        f3.write(str(processed)+" "+str(len(pd))+" "+str(temps)+" "+str(tot)+"\n")
        f3.close()
        f4 = open("Expe/Output/sig_unknot","a")
        f4.write(str(Link.fromPD(pd).knotSig())+"\n")
        f4.close()
    #for n in names:
    #    print(n)
    print()
    #print(pd)
    print()

    # View the knot diagram using the PLink viewer.
    #NOTE This doesn't seem to work on all machines.
    #comp.view().window.mainloop()

    # Print knot signature.
    #print( Link.fromPD(pd).knotSig() )
