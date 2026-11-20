"""
Use:
hard_sphere.py <total> <method> options <source file> <line number>

Try to generate <total> tough triangulations of the 3-sphere by trying attempts (5 by default) 
time to fill the complement of a tough solid torus using given <method>. The complement is chosen
to be the complement on a hard diagram of the unknot described by its signature. 
The signature is taken in <source file> if given, and is the one stored in line <line number> 
if provided too, otherwise it is random. If no <source file> is provided, generates 
a hard diagram of the unknot using 14 workers by default. All data is reccorded in Expe/Output/
"""
from timeit import default_timer
from sys import argv, stdout
from multiprocessing import Pool, TimeoutError
import snappy
from regina import *
from Expe.unknot import attemptHardUnknot
from Expe.fileman import FileToLists, knotSigToTri, recordHardDiagram, recordHardTorus, recordHardSphere, FileSize
from hard_unknot import randomHardUnknot
from hard_torus import attemptHardComplement
from glueknots import glueKnotExteriors
import random
BOUNDARYLOOP=True #flag for alternate algo for longitude/meridian

def fill_LayeredTorus(tri):
    """
    For tri a knot complement, fill the exterior with a solid torus
    swaping longitude and meridians
    """
    Fill = Triangulation3().fromSig("dHKcbcchas")
    return glueKnotExteriors(tri,Fill,True,BOUNDARYLOOP)

def fill_Trefoil(tri):
    """
    For tri a knot complement, fill the exterior with a trefoil 
    complement swaping longitude and meridians
    """
    Fill = Triangulation3().fromSig("fLHPccdeeeqcieh")
    return glueKnotExteriors(tri,Fill,True,BOUNDARYLOOP)

def fill_FigEight(tri):
    """
    For tri a knot complement, fill the exterior with a figure
    eight knot complement swaping longitude and meridians
    """
    Fill = Triangulation3().fromSig("kfLPfzQQdefghjiijjramkrqudaj")
    return glueKnotExteriors(tri,Fill,True,BOUNDARYLOOP)


def fill_Mirror(tri):
    """
    For tri a knot complement, fill the complement with a copy
    of itself swaping longitude and meridians
    """
    return glueKnotExteriors(tri,tri,True,BOUNDARYLOOP)


def fill_Random(tri, name = False):
    """
    For tri a knot complement, fill the complement with a copy
    of itself swaping longitude and meridians
    """

    knots = snappy.HTLinkExteriors(cusps=1)
    k = knots.random() #keep for name reccording
    K = k.link()
    #Convert into a Regina Link
    KPD = K.PD_code()
    KPD = [[i+1 for i in list(x)] for x in KPD]
    Kreg = Link().fromPD(KPD)
    Fill = knotSigToTri(Kreg.sig())
    if name :
        return glueKnotExteriors(tri,Fill,True,BOUNDARYLOOP),k.name()
    else:
        print(k.name())
        return glueKnotExteriors(tri,Fill,True,BOUNDARYLOOP)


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
                if tri.simplify():
                    broken = True
                    break
            if not broken :
                if not simplified:
                    return tri
    return None

def attemptHardSphere(tri, method, fillfun = None):
    """
    Try to generate a hard sphere from tri with the given method. 
    """

    T = Triangulation3(tri)
    if fillfun is None:
        if method == 0:
            fillfun = fill_LayeredTorus
        elif method == 1:
            fillfun = fill_Trefoil
        elif method == 2:
            fillfun = fill_FigEight
        elif method == 3:
            fillfun = fill_Mirror
        elif method == 4:
            fillfun = fill_Random 
        else : 
            print("No method, no filling given, nothing happened")
            return None
    S = fillfun(T)
    S = certifyToughness(S)
    return S

if __name__ == "__main__":
    total = int(argv[1])
    method = str(argv[2])
    attempts = 10
    workers = 14
    
    try:
        filename = str(argv[3])
    except IndexError:
        filename = None

    
    try:
        index = int(argv[4])
    except IndexError:
        index = None
    
    try:
        code = ["torus","trefoil","eight","mirror","random"].index(method)
    except ValueError:
        print("method not recognised try either torus, trefoil, eight, mirror, random")
        exit()

    if filename is not None:
        Siglist = FileToLists(filename)
        alea = (index is None)
        for i in range(total):  
            print("Generation of tough sphere", i)
            generated = False
            start = default_timer()
            tries = 0
            while not generated:
                if alea:
                    index = random.randint(0,len(Siglist)-1)
                sig = Siglist[index]
                T = Triangulation3().fromSig(sig)
                print("Generation {}: trying from {}, number of tries:{} ".format(i, index, tries))
                for _ in range(attempts):
                    tries += 1
                    S = attemptHardSphere(T, code)
                    if S is not None:
                        end = default_timer()
                        recordHardSphere("Expe/Output/Sphere/","_sphere",S, index, tries, end-start, method, end-start)
                        generated = True
                        break
    else:
        for i in range(total):
            print()
            print("Generation of hard solid sphere", i)
            generated = False
            
            start = default_timer()
            tries = 0
    
            while not generated:
                print("attempd hard unknot diagram")
                names, pd , time, generated, processed = randomHardUnknot(workers, attempts)
                
                recordHardDiagram("Expe/Output/Unknot/","_unknot",pd, processed, time, generated, names)
                index = FileSize("Expe/Output/Unknot/data_unknot")-1 
                Tor = attemptHardComplement(Link.fromPD(pd).knotSig())
                while Tor is None:
                    Tor = attemptHardComplement(Link.fromPD(pd).knotSig())
                end = default_timer()
                recordHardTorus("Expe/Output/Torus/","_torus",Tor, index, tries, end-start-time, "from_scratch", end-start)
                time = start-end
                index = FileSize("Expe/Output/Torus/data_torus")-1 
                for _ in range(10*attempts):
                    tries += 1
                    S = attemptHardSphere(Tor, code)
                    if S is not None:
                        end = default_timer()
                        recordHardSphere("Expe/Output/Sphere/","_sphere",S, index, tries, end-start-time, method+"_from_scratch", end-start)
                        generated = True
                        break
    
    print()
