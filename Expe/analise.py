"""
Print the average values with variance of a diagram generation file
"""
from sys import argv, stdout
from math import sqrt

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
    


if __name__ == "__main__":
    file_name= str( argv[1] )
    if len(argv) > 2:
        analise_size = int(argv[2])
    sample_size=0
    tmp_line = []
    generated, processed, times = [] ,[],[]

    with open(file_name,"r") as file:
        while True:
            line = file.readline()
            if not line or (len(argv)>2 and sample_size >= analise_size):
                break
            tmp_line = line.split()
            generated.append(int(tmp_line[0]))
            processed.append(int(tmp_line[1]))
            times.append(float(tmp_line[2]))
            sample_size += 1

    print(sample_size," elements in the sample")
    print("Average processed {} with standard deviation {}".format(average(processed), sqrt(variance(processed))))
    print("Average generated {} with standard deviation {}".format(average(generated), sqrt(variance(generated))))
    print("Average time {} seconds with standard deviation {}".format(average(times), sqrt(variance(times))))

