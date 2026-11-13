"""
Manipulation of data in files
"""
import sys
from regina import *
import snappy

def FileToLists(filename):
    """
    List of lines as str in filename
    """
    data = []
    with open(filename, 'r') as file:
        while True:
            l = file.readline()
            if not l:
                break
            data.append(l)
    return data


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

def ListToFile(l,filename):
    """
    Writes each element of l as a line in filename.
    """
    with open(filename,'a') as file:
        for x in l:
            file.write(str(x)+"\n")

#def SigToTri(line):
#    return

if __name__ == "__main__":
    # Try to parse user input as a knot.
    
    try:
        filename = sys.argv[1]
    except IndexError:
        filename = None
    
    try:
        outname = sys.argv[2]
    except IndexError:
        outname = None
  
    S = PDFileToLists("Output/diag_unknot")
    S = [len(x) for x in S]
    L = FileToLists(filename)
    L = [x[:-1] for x in L]
    L = [x.split() for x in L]
    data = []
    for i in range(len(L)):
        out = str(L[i][1])+" "+str(S[i])+" "+str(L[i][2])+" "+str(L[i][0])
        data.append(out)
