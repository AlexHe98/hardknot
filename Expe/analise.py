"""
Print the average values with variance of a diagram generation file or info about given object

Use : python Expe/analise.py -l <type_object> <line_number>
      python Expe/analise.py -h <type_object> <line_number>
      python Expe/analise.py -a <type_object>   option <subtype>
"""
from sys import argv, stdout
from math import sqrt
from Expe.fileman import FileToLists, get_line, get_lines

def average(l):
    """
    average value of elements of l
    """
    
    avg = sum(l)
    if len(l) == 0:
        return 0
    else:
        return avg/len(l)

def variance(l):
    """
    variance of elements of l
    """
    avg = average(l)
    variance = sum((x-avg)*(x-avg) for x in l)
    if len(l) == 0:
        return 0
    else : 
        return variance/len(l)
   
def print_info(kind, num):
    """
    print all info of i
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
    print all info of i of type kind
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


def analyse(kind, subtype = None):
    data = extract_data(kind, True)
    if subtype is None:
        print(len(data)," elements in the sample")



def bullshit():
    if len(argv) > 2:
        analise_size = int(argv[2])
    sample_size=0
    tmp_line = []
    size, processed, times = [],[],[]

    with open(file_name,"r") as file:
        while True:
            line = file.readline()
            if not line or (len(argv)>2 and sample_size >= analise_size):
                break
            tmp_line = line.split()
            size.append(int(tmp_line[1]))
            processed.append(int(tmp_line[0]))
            times.append(float(tmp_line[2]))
            sample_size += 1

    print(sample_size," elements in the sample")
    print("Average processed {} with standard deviation {}".format(average(processed), sqrt(variance(processed))))
    print("Average size {} with standard deviation {}".format(average(size), sqrt(variance(size))))
    print("Average time {} seconds with standard deviation {}".format(average(times), sqrt(variance(times))))



if __name__ == "__main__":
    print()
    print()
