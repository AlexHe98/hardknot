"""
hard_torus.py t attempts X 

Try to generate t triangulations of the hard solid torus by trying attempts time
on the complement on a hard diagram of the unknot. If X is a file it is done 
on a random signature of the file. Otherwise, it should be a number of workers
which will to create such a diagram first. 
All data is reccorded in our files
"""
from timeit import default_timer
from sys import argv, stdout
from multiprocessing import Pool, TimeoutError
import snappy
from regina import *
from Expe.unknot import attemptHardUnknot
from Expe.composite import attemptHardComposite
from Expe.fileman import FileToLists, knotSigToTri, recordHardUnknot, recordHardSphere, FileSize
from hard_unknot import randomHardUnknot
from glueknots import glueKnotExteriors
import random


def fill_LayeredTorus(tri):
    """
    For tri a knot complement, fill the exterior with a solid torus
    swaping longitude and meridians
    """
    Fill = Triangulation3().fromSig("dHKcbcchas")
    return glueKnotExteriors(tri,Fill)

def fill_Trefoil(tri):
    """
    For tri a knot complement, fill the exterior with a trefoil 
    complement swaping longitude and meridians
    """
    Fill = Triangulation3().fromSig("fLHPccdeeeqcieh")
    return glueKnotExteriors(tri,Fill)

def fill_FigEight(tri):
    """
    For tri a knot complement, fill the exterior with a figure
    eight knot complement swaping longitude and meridians
    """
    Fill = Triangulation3().fromSig('kfLPfzQQdefghjiijjramkrqudaj')
    return glueKnotExteriors(tri,Fill)

def fill_Mirror(tri):
    """
    For tri a knot complement, fill the complement with a copy
    of itself swaping longitude and meridians
    """
    return glueKnotExteriors(tri,tri)

def certifyToughness(tri, tough_cap = 25, furturHeuristic=False):
    """
    Test whether T is tough by siplifying it until it becomes 
    trivial or survives tough_cap simplify in a row.
    """
    simplified = False
    while tri.size() >= 2:
        simplified = tri.simplify()
        if not simplified:
            broken = False
            for _ in range(tough_cap):
                if T.simplify():
                    broken = True
                    break
            if not broken :
                #if furturHeuristic:
                #    simplified = tri.simplifyUpDown(512)
                if not simplified:
                    return T
    return None

if __name__ == "__main__":
    total = int(argv[1])
    attempts = int(argv[2])
    #print( "{} workers.".format(workers) )
    #print()
   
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
                names, pd , time, generated, processed = randomHardUnknot(workers, attempts)
                
                recordHardUnknot("Expe/Output/Unknot/","_unknot",pd, processed, time, generated, names)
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
