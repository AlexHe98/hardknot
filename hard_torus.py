"""
Use:
hard_torus.py <total> <attempts> <workers>/<source file>

Try to generate <total> tough triangulations of solid torus by trying <attempts> time
on the complement on a hard diagram of the unknot. If <source file> is provided it 
is done on a random signature of the file. Otherwise, it should be a number <workers> of workers
which will to create such a diagram first. All data is reccorded in Expe/Output/
"""
from timeit import default_timer
from sys import argv, stdout
from multiprocessing import Pool, TimeoutError
import snappy
from regina import *
from Expe.unknot import attemptHardUnknot
from Expe.fileman import FileToLists, knotSigToTri, recordHardDiagram, recordHardTorus, FileSize
from genrand.unknot import randomHardUnknot
import random


NUM_SUMMANDS = 2


def attemptHardComplement(sig, tough_cap = 25):
    """
    Attempt to get a hard complement from sig, signature of a knot, checking tough_cap 
    simplify to certify toughness.
    """
    T = knotSigToTri(sig)
    simplified = False
    while T.size() >= 2:
        simplified = T.simplify()
        if not simplified:
            broken = False
            for _ in range(tough_cap):
                if T.simplify():
                    broken = True
                    break
            if not broken :
                return T
    return None


if __name__ == "__main__":
    total = int(argv[1])
    attempts = int(argv[2])
   
    try:
        filename = None
        workers = int(argv[3])
    except ValueError:
        filename = str(argv[3])
        
    if filename is not None:
        S = FileToLists(filename)
        for i in range(total):  
            print("Generation of hard solid torus", i)

            generated = False
            start = default_timer()
            tries = 0
            while not generated:
                index = random.randint(0,len(S)-1)
                sig = S[index]
                for _ in range(attempts):
                    tries += 1
                    T = attemptHardComplement(sig)
                    if T is not None:
                        end = default_timer()
                        recordHardTorus("Expe/Output/Torus/","_torus",T, index, tries, end-start, "from_file", end-start)
                        generated = True
                        break
                if T is None:
                    with open("Expe/Output/Torus/fail_torus","a") as file:
                        file.write(str(index+1)+" "+str(attempts)+"\n")

    else:
        for i in range(total):
            print()
            print("Generation of hard solid torus", i)
            generated = False
            
            start = default_timer()
            tries = 0
    
            while not generated:
                print("attempd hard unknot diagram")
                names, pd , time, generated, processed, ignored_ = randomHardUnknot(
                        NUM_SUMMANDS, workers, attempts)
                
                recordHardDiagram("Expe/Output/Unknot/","_unknot",pd, processed, time, generated, names)
                index = FileSize("Expe/Output/Unknot/data_unknot")-1 
                for _ in range(attempts):
                    tries += 1
                    T = attemptHardComplement(Link.fromPD(pd).knotSig())
                    if T is not None:
                        end = default_timer()
                        recordHardTorus("Expe/Output/Torus/","_torus",T, index, tries, end-start-time, "from_scratch", end-start)
                        generated = True
                        break
                if T is None:
                    with open("Expe/Output/Torus/fail_torus","a") as file:
                        file.write(str(index+1)+" "+str(attempts)+"\n")
    
    print()
