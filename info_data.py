"""
Print the average values with variance of a diagram generation file or info about given object

Use : python info_data.py -l <type_object> <line_number>
      python info_data.py -h <type_object> <line_number>
      python info_data.py -a <type_object>   option <subtype>
      python info_data.py -o <type_object>   option <size>
"""
from argparse import ArgumentParser
#TODO
import sys
from experiments.analise import analyse, order_data, print_history, print_info


_DESCRIPTION = "Query data in the experiments/ directory."
_OBJECT_TYPES = {
        "unknot": "Unknot",
        "composite": "Composite",
        "sphere": "Sphere",
        "updown": "UpDown",
        "torus": "Torus" }
_OBJECT_TYPES_HELP = "Allowed values for <object_type> are: " +\
        ", ".join(_OBJECT_TYPES)


if __name__ == "__main__":
    parser = ArgumentParser(description=_DESCRIPTION)

    # Mode.
    modeGroup = parser.add_argument_group(title="mode")
    exclusiveModes = modeGroup.add_mutually_exclusive_group(required=True)
    exclusiveModes.add_argument(
            "-l", "--line",
            action="store", dest="line",
            nargs=2, metavar=("<object_type>", "<line_number>"),
            help="Display information about the example of the given " +\
                    "<object_type> at the given <line_number> in the " +\
                    "experiments/ database. " +\
                    _OBJECT_TYPES_HELP )
    exclusiveModes.add_argument(
            "-d", "--detail",
            action="store", dest="history",
            nargs=2, metavar=("<object_type>", "<line_number>"),
            help="Display a detailed history of how we generated the " +\
                    "example of the given <object_type> at the given " +\
                    "<line_number> in the experiments/ database. " +\
                    _OBJECT_TYPES_HELP )
    exclusiveModes.add_argument(
            "-a", "--analyse",
            action="store", dest="analyse",
            nargs="+", metavar=("<object_type>", "<subtype>"),
            help="Display averages and standard deviations for examples " +\
                    "of the given <object_type> in the experiments/ " +\
                    "database. " +\
                    _OBJECT_TYPES_HELP )
    exclusiveModes.add_argument(
            "-o", "--order",
            action="store", dest="analyse",
            nargs="+", metavar=("<object_type>", "<count>"),
            help="Display examples of the given <object_type> in the " +\
                    "experiments/ database, sorted in ascending order by " +\
                    "size. If the optional <count> is provided, then " +\
                    "only the first <count> examples in the sorted list " +\
                    "will be displayed. " +\
                    _OBJECT_TYPES_HELP )

    # Handle modes.
    args = parser.parse_args()
    #TODO Wheels are off!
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


