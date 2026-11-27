"""
Functions to extract and analyse the data stored in the data base Expe/Output
"""
from sys import argv, stdout
from math import sqrt
from Expe.fileman import FileToLists, get_line, get_lines

def average(l):
    """
    average value of elements of the list l
    """
    
    avg = sum(l)
    if len(l) == 0:
        return 0
    else:
        return avg/len(l)

def variance(l):
    """
    variance of elements of the list l
    """
    avg = average(l)
    variance = sum((x-avg)*(x-avg) for x in l)
    if len(l) == 0:
        return 0
    else : 
        return variance/len(l)
   
def print_info(kind, num):
    """
    print all info of data of type kind stored in line num
    """
    ref_folder = dict([["unknot","Unknot"],["composite","Composite"],["sphere","Sphere"],["updown","UpDown"],["torus","Torus"]])
    ref = ref_folder[kind]
    folder = "Expe/Output/"+ref+"/"
    print("Information of {} number {} from {}".format(kind, num, folder))
    print()

    infoToGet = [ x.split() for x in get_lines(folder+".info")]
    for i in range(0,len(infoToGet[0])):
        typefile = infoToGet[0][i]
        info = get_line(folder+typefile+"_"+kind, num)
        if infoToGet[1][i] == "_":
            info = info.split()
            data_format = [x.split() for x in get_lines(folder+".format_"+infoToGet[0][i])]
            for j in range(len(data_format[0])):
                if int(data_format[2][j]) == 1:
                    print(data_format[0][j].replace("_"," ")+":",info[j])
        else:
            if len(info) >= 5:
                print(infoToGet[1][i].replace("_"," ")+":")
                print(info)
            else:
                print(infoToGet[1][i].replace("_"," ")+":",info)
    print()

   
def print_history(kind, num):
    """
    print all info of the data of type kind of stored in line num
    """
    ref_order = dict([["unknot",["unknot"]],
                      ["composite",["composite"]],
                      ["sphere",["sphere","torus","unknot"]],
                      ["updown",["updown","sphere","torus","unknot"]],
                      ["torus",["torus","unknot"]]])
    ref_folder = dict([["unknot","Unknot"],["composite","Composite"],["sphere","Sphere"],["updown","UpDown"],["torus","Torus"]])

    index = num 
    for i in range(len(ref_order[kind])):
        hist = ref_order[kind][i]
        ref = ref_folder[hist]
        folder = "Expe/Output/"+ref+"/"
        print_info(hist, index)
        if i < len(ref_order[kind])-1:
            index = int(get_line(folder+"index_"+hist,index))
            print()
        
def extract_data(kind, pattern = False):
    """
    list of lines of Expe/Output/data_kind in machine format
    """
    
    ref_folder = dict([["unknot","Unknot"],["composite","Composite"],["sphere","Sphere"],["updown","UpDown"],["torus","Torus"]])
    ref = ref_folder[kind]
    folder = "Expe/Output/"+ref+"/"
    data_format = [x.split() for x in get_lines(folder+".format_data")]
    data = [x. split() for x in get_lines(folder+"data_"+kind)]
    for i in range (len(data_format[2])):
        data_format[2][i] = int(data_format[2][i])
    for x in data:
        for i in range (len(data_format[0])):
            if data_format[1][i]=='int':
                x[i] = int(x[i])
            elif data_format[1][i] == 'float':
                x[i] = float(x[i])
            elif data_format[1][i] == 'str':
                x[i] = str(x[i])
            else:
                x[i] = None
    if pattern:
        refined = []
        for x in data:
            x_refined = []
            for i in range (len(data_format[2])):
                if data_format[2][i] == 1 and type(x[i]) != str:
                    x_refined.append(x[i])
            refined.append(x_refined)
        return refined
    else:
        return data

def extract_pattern(kind, lower = False):
    """
    list of headlines for data of type kind
    """
    ref_folder = dict([["unknot","Unknot"],["composite","Composite"],["sphere","Sphere"],["updown","UpDown"],["torus","Torus"]])
    ref = ref_folder[kind]
    folder = "Expe/Output/"+ref+"/"
    data_format = [x.split() for x in get_lines(folder+".format_data")]
    pattern = []
    for i in range (len(data_format[2])):
        if data_format[2][i] == '1' and  data_format[1][i] != 'str':
                 pattern.append(data_format[0][i].replace("_"," "))
    if lower:
        for i in range(len(pattern)):
            pattern[i] = pattern[i][:1].lower() + pattern[i][1:]
    return pattern


def analyse(kind, subtype = None):
    """
    Compute and prints the average and standerd deviation for the data of type kind, or
    subset generated using method subtype stored in data of type kind
    """
    data = extract_data(kind, True)
    if subtype != None:
        data_raw = extract_data(kind)
        data = [data[i] for i in range(len(data)) if subtype in data_raw[i]]
        print(len(data)," elements in the sample, out of", len(data_raw))
    else:
        print(len(data)," elements in the sample")
    names = extract_pattern(kind)
    for i in range(len(names)):
        data_col = [x[i] for x in data]
        print("{}: average {} with standard deviation {}".format(names[i], average(data_col), sqrt(variance(data_col))))

def order_data(kind, tail = None):
    """
    return data_kind ordered by size of object, with line nnumber added at the end, only the tail
    smaller of them if tail is specified. 
    """
    data = extract_data(kind)
    data = [data[i]+[str("line number ")+str(i+1)] for i in range(len(data))]
    data.sort()
    if tail is None:
        return data
    else:
        return data[:tail]

if __name__ == "__main__":
    print()
    print()
