"""
Print the average values with variance of a diagram generation file or info about given object

Use : python info_data.py -l <type_object> <line_number>
      python info_data.py -h <type_object> <line_number>
      python info_data.py -a <type_object>   option <subtype>
      python info_data.py -o <type_object>   option <size>
"""
from sys import argv, stdout, exit
from math import sqrt
from Expe.fileman import FileToLists, get_line, get_lines
from Expe.analise import analyse, print_info, print_history, order_data

if __name__ == "__main__":
    mode = str( argv[1] )
    if mode == "-l":
        try:
            kind = str(argv[2])
            num = int(argv[3])
        except IndexError:
            print("Specify type of object (composite, unknot, torus, sphere, updown) and line number.")
            sys.exit()
        print_info(kind,num)
    elif mode == "-h":
        try:
            kind = str(argv[2])
            num = int(argv[3])
        except IndexError:
            print("Specify type of object (composite, unknot, torus, sphere, updown) and line number.")
            sys.exit()
        print_history(kind,num)
    elif mode == "-a":
        try:
            kind = str(argv[2])
        except IndexError:
            print("Specify type of object (composite, unknot, torus, sphere, updown) and subtype as option")

        try:
            subtype = str(argv[3])
        except IndexError:
            subtype = None
        analyse(kind, subtype)
    elif mode == "-o":
        try:
            kind = str(argv[2])
        except IndexError:
            print("Specify type of object (composite, unknot, torus, sphere, updown) and size of tail as option")

        try:
            tail = int(argv[3])
        except IndexError:
            subtype = None
        for x in order_data(kind, tail):
            print(x)
    else:
        print("First argument non recognised, try -h (history), -l (line), or -a (analyse)")
        exit()


