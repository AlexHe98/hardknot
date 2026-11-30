"""
Manipulation of data in files
"""
import random
from regina import *

def FileToLists(filename):
    """
    List of lines as str in filename
    """
    data = []
    with open(filename, 'r') as file:
        for line in file:
            data.append(line)
    return data

def get_line(filename,i):
    """
    return line number i in the file filename filename
    """
    return get_lines(filename)[i-1]

def get_lines(filename):
    """
    return the lines of in the file filename
    """
    return [x.replace("\n","") for x in FileToLists(filename)]


def iteratePDFile(filename):
    """
    Yields all PD codes in the given filename.
    """
    with open( filename, 'r' ) as file:
        for line in file:
            yield PDstrToList(line)
    return


def PDFileToLists(filename):
    """
    list of lines as PD code in filename
    """
    data = []
    with open(filename, 'r') as file:
        while True:
            l = file.readline()
            if not l:
                break
            data.append(PDstrToList(l))
    return data


def PDstrToList(line):
    """
    Transform line, PD code given as an str to a list
    """
    l = line
    l = l.replace("[(","").replace(")]","").replace(", ",",")
    l = l.split('),(')
    for i in range(len(l)):
        l[i] = l[i].split(",")
        for j in range(len(l[i])):
            l[i][j] = int(l[i][j])
    return l

def sequenceToFile(l,filename):
    """
    Writes each element of of the given sequence l as a line in filename.

    Note that this function overwrites the contents of the given filename.
    """
    with open(filename,'w') as file:
        for x in l:
            file.write(str(x)+"\n")

def knotSigToTri(line):
    """
    return a triangulation of the complement of the knot association to the knot
    signature line with boundary.
    """
    K = Link.fromSig(line)
    T = K.complement()
    T.truncateIdeal()
    return T

def FileSize(filename):
    """
    Number of lines in the file filename.
    """
    with open(filename, "r") as file:
        filesize = len(file.readlines())
    return filesize

def recordHardDiagram(folder, kind, pd, processed, time, generated, names):
    """
    reccords data of generated hard unknot in folder.
    """
    
    #Sanity check on book-keeping, show parameters in case it fails
    filesize = FileSize(folder+"pd"+kind)
    if (filesize != FileSize(folder+"data"+kind) or filesize != FileSize(folder+"sig"+kind) or filesize != FileSize(folder+"names"+kind)):
        print("not all reccord files have same size")
        print()
        print(pd, processed, time, generated)
        print()
        raise IndexError()
        
    #Writing in files    
    with open(folder+"pd"+kind,"a") as file:
         file.write(str(pd)+"\n")
    with open(folder+"names"+kind,"a") as file:
         file.write(names[0]+","+names[1]+"\n")    
    with open(folder+"data"+kind,"a") as file:
         file.write(str(len(pd))+" "+str(processed)+" "+str(time)+" "+str(generated)+"\n")
    with open(folder+"sig"+kind,"a") as file:
         file.write(str(Link.fromPD(pd).knotSig())+"\n")

def recordHardTorus(folder, kind, triangulation, index, tries, time, method, total_time=0):
    """
    reccords data of generated hard solid torus in folder.
    """
   
    #Sanity check on book-keeping, show parameters in case it fails
    filesize = FileSize(folder+"data"+kind)
    if (filesize != FileSize(folder+"index"+kind) or filesize != FileSize(folder+"sig"+kind)):
        print("not all reccord files have same size")
        print()
        print(triangulation, index, tries, time)
        print()
        raise IndexError()
        
    #Writing in files    
    with open(folder+"sig"+kind,"a") as file:
         file.write(triangulation.sig()+"\n")
    #with open(folder+"encoding"+kind,"a") as file:
    #     file.write(triangulation.tightEncoding()+"\n")
    with open(folder+"index"+kind,"a") as file:
         file.write(str(index+1)+"\n")    
    with open(folder+"data"+kind,"a") as file:
         file.write(str(triangulation.size())+" "+str(tries)+" "+str(time)+" "+method+" "+str(total_time)+"\n")

def recordHardSphere(folder, kind, triangulation, index, tries, time, method, total_time=0):
    """
    reccords data of generated hard sphere torus in folder.
    """
   
    #Sanity check on book-keeping, show parameters in case it fails
    filesize = FileSize(folder+"data"+kind)
    if (filesize != FileSize(folder+"index"+kind) or filesize != FileSize(folder+"sig"+kind)):
        print("not all reccord files have same size")
        print()
        print(triangulation, index, tries, time)
        print()
        raise IndexError()
        
    #Writing in files    
    with open(folder+"sig"+kind,"a") as file:
         file.write(triangulation.sig()+"\n")
    #with open(folder+"encoding"+kind,"a") as file:
    #     file.write(triangulation.tightEncoding()+"\n")
    with open(folder+"index"+kind,"a") as file:
         file.write(str(index+1)+"\n")    
    with open(folder+"data"+kind,"a") as file:
         file.write(str(triangulation.size())+" "+str(tries)+" "+str(time)+" "+method+" "+str(total_time)+"\n")

def sample(filename, num = None):
    """
    return a line of filename. It is random if none is given and prints the number in this case.
    """
    with open(filename,"r") as file:
        flines = file.readlines()
    if num is None:
        num = random.randint(0,len(flines)-1)
        print("Line number",num)
    else:
        num = num-1
    return flines[num].replace("\n","")

def sampleTri(filename=None):
    """
    returns a random triangulation from a given signature file, if none given, takes Output/sig_sphere
    """
    if filename is None:
        return Triangulation3().fromSig(sample("experiments/Output/Sphere/sig_sphere"))
    else:
        return Triangulation3().fromSig(sample(filename))

def REAPR_code(pd_code):
    """
    return a REAPR code from a pd code
    """
    reaprPD = ""
    for crossing in pd_code:
        reaprCrossing = ""
        for strand in crossing:
            # Knoodle uses 0-indexed PD codes.
            reaprCrossing += str(strand - 1) + "\t"
        reaprPD += reaprCrossing.rstrip() + "\n"
    return reaprPD

if __name__ == "__main__":
    
    print()
    print()
