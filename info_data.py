"""
Print the average values with variance of a diagram generation file or info about given object

Use : python info_data.py -l <type_object> <line_number>
      python info_data.py -h <type_object> <line_number>
      python info_data.py -a <type_object>   option <subtype>
      python info_data.py -o <type_object>   option <size>
"""
import sys
from experiments.analise import analyse, order_data, print_history, print_info


if __name__ == "__main__":
    mode = str( sys.argv[1] )
    if mode == "-l":
        try:
            kind = str(sys.argv[2])
            num = int(sys.argv[3])
        except IndexError:
            print("Specify type of object (composite, unknot, torus, sphere, updown) and line number.")
            sys.exit()
        print_info(kind,num)
    elif mode == "-h":
        try:
            kind = str(sys.argv[2])
            num = int(sys.argv[3])
        except IndexError:
            print("Specify type of object (composite, unknot, torus, sphere, updown) and line number.")
            sys.exit()
        print_history(kind,num)
    elif mode == "-a":
        try:
            kind = str(sys.argv[2])
        except IndexError:
            print("Specify type of object (composite, unknot, torus, sphere, updown) and subtype as option")

        try:
            subtype = str(sys.argv[3])
        except IndexError:
            subtype = None
        analyse(kind, subtype)
    elif mode == "-o":
        try:
            kind = str(sys.argv[2])
        except IndexError:
            print("Specify type of object (composite, unknot, torus, sphere, updown) and size of tail as option")

        try:
            tail = int(sys.argv[3])
        except IndexError:
            tail = None
        for x in order_data(kind, tail):
            print(x)
    else:
        print("First argument non recognised, try -h (history), -l (line), or -a (analyse)")
        sys.exit()


